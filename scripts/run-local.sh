#!/usr/bin/env bash
# Start everything the chat app needs, on this machine:
#
#   8081  embedding model (llama-server)
#   8082  reranker (llama-server)
#   8083  LLM (llama-server)
#   8000  API (src/regready/api.py)
#   3000  chat front end (web/)
#
# The models download from Hugging Face on the first run (about 25 GB) and
# use about 30 GB of memory together. Logs go to data/logs/. Once everything
# is up, the API log is also shown here, with a trace of each question.
# Press Ctrl-C to stop everything.
#
# Run: scripts/run-local.sh

set -euo pipefail
cd "$(dirname "$0")/.."

missing=0
need() {
  if ! command -v "$1" >/dev/null; then
    echo "Missing: $1. $2" >&2
    missing=1
  fi
}
need llama-server "Install llama.cpp, for example with: brew install llama.cpp"
need uv "Install uv: https://docs.astral.sh/uv/"
need node "Install Node.js 24 or later: https://nodejs.org"
need pnpm "Install pnpm: https://pnpm.io/installation"
need curl "Install curl."
if [ "$missing" = 1 ]; then
  exit 1
fi

if [ ! -f data/chunks/blocks.jsonl ] || [ ! -d data/vectors ] || [ ! -f data/catalog/vectors.npy ]; then
  echo "No index in data/. Run the pipeline first, as README.md describes." >&2
  exit 1
fi

LOGS=data/logs
mkdir -p "$LOGS"

# A service left over from an earlier run would answer in place of the new
# one, which then fails to start.
for port in 8081 8082 8083 8000 3000; do
  if curl -s -o /dev/null "http://127.0.0.1:$port"; then
    echo "Port $port is in use. Stop whatever runs there first." >&2
    exit 1
  fi
done

# Stop every process this script started when it exits, including on Ctrl-C.
# The trap removes itself first, because kill 0 also signals this script.
trap 'trap - INT TERM EXIT; echo "Stopping."; kill 0' INT TERM EXIT

# The local path of a model file, downloaded on first use.
model() {
  uv run hf download "$1" "$2" --quiet
}

# Wait until url answers, or stop if the process behind it has died.
wait_for() {
  local name=$1 url=$2 pid=$3 log=$4
  echo "Waiting for $name."
  until curl -sf "$url" >/dev/null; do
    if ! kill -0 "$pid" 2>/dev/null; then
      echo "$name failed to start. Last lines of $log:" >&2
      tail -20 "$log" >&2
      exit 1
    fi
    sleep 2
  done
}

echo "Checking models. The first run downloads them."
EMBEDDING=$(model Qwen/Qwen3-Embedding-4B-GGUF Qwen3-Embedding-4B-Q8_0.gguf)
RERANKER=$(model ggml-org/Qwen3-Reranker-0.6B-Q8_0-GGUF qwen3-reranker-0.6b-q8_0.gguf)
LLM=$(model ggml-org/Qwen3.6-35B-A3B-GGUF Qwen3.6-35B-A3B-Q4_K_M.gguf)

llama-server -m "$EMBEDDING" --embedding --pooling last -c 8192 -b 8192 -ub 8192 \
  --host 127.0.0.1 --port 8081 >"$LOGS/embedding.log" 2>&1 &
EMBEDDING_PID=$!
llama-server -m "$RERANKER" --reranking -c 16384 -b 8192 -ub 8192 \
  --host 127.0.0.1 --port 8082 >"$LOGS/reranker.log" 2>&1 &
RERANKER_PID=$!
llama-server -m "$LLM" -c 32768 -np 1 --jinja \
  --host 127.0.0.1 --port 8083 >"$LOGS/llm.log" 2>&1 &
LLM_PID=$!

wait_for "embedding server" http://127.0.0.1:8081/health "$EMBEDDING_PID" "$LOGS/embedding.log"
wait_for "reranker server" http://127.0.0.1:8082/health "$RERANKER_PID" "$LOGS/reranker.log"
wait_for "LLM server" http://127.0.0.1:8083/health "$LLM_PID" "$LOGS/llm.log"

uv run uvicorn regready.api:app --host 127.0.0.1 --port 8000 >"$LOGS/api.log" 2>&1 &
wait_for "API" http://127.0.0.1:8000/docs $! "$LOGS/api.log"

if [ ! -d web/node_modules ]; then
  echo "Installing the front end's packages."
  pnpm --dir web install --frozen-lockfile >"$LOGS/pnpm-install.log" 2>&1
fi
pnpm --dir web dev >"$LOGS/web.log" 2>&1 &
wait_for "chat front end" http://127.0.0.1:3000 $! "$LOGS/web.log"

echo "Ready: open http://localhost:3000. Press Ctrl-C to stop."
echo "Chat activity from the API log ($LOGS/api.log) follows."
# Shows each question's trace lines, and any API errors, as they happen.
tail -n 0 -F "$LOGS/api.log" &
wait
