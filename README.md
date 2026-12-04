# regready

regready finds and cites the provisions of five EU digital regulations that answer a question: the AI Act, GDPR, DORA, NIS2 and the Data Act. It does not give legal advice.

The project compares three ways of answering: classic retrieval, an agent that uses retrieval tools, and a hybrid of the two. Each is compared with a frontier model that answers without retrieval. Classic retrieval and the hybrid mode are built. See [AGENTS.md](AGENTS.md) for the approach.

## Status

Done: corpus, eval set, parsing, cross-references, chunking, the retrieval scorer, BM25, dense and hybrid retrieval, reranking, query rewriting, a router that finds the topics of a question before searching, named lookup, reference links, parent reranking and reference groups, answer generation with a local LLM (classic RAG and a hybrid mode with search and fetch tools), a chat front end, a blind frontier comparison on all 24 questions (`eval/baselines/`), a run-to-run variance study, and 20 held-out questions. See [eval/experiments.md](eval/experiments.md) for results.

Next: hand labels to validate the Claude judge (`eval/labels/`), review of the held-out questions, and the agentic mode. A first agentic mode was removed (see eval/experiments.md).

## Requirements

- Python 3.13 or later
- [uv](https://docs.astral.sh/uv/)
- [llama.cpp](https://github.com/ggml-org/llama.cpp) for the local models, such as `brew install llama.cpp`
- Node.js 24 or later and [pnpm](https://pnpm.io/installation), for the chat front end

Install the dependencies:

```bash
uv sync
```

## Run the pipeline

Each stage reads the output of the stage before it and writes its own output to `data/`. Git ignores `data/`, so run every stage once after cloning.

| Stage | Command | Output |
|---|---|---|
| Extract text from the PDFs with docling | `uv run python -m regready.extract` | `data/extracted/` |
| Clean the docling output | `uv run python -m regready.clean` | `data/cleaned/` |
| Parse into legal units | `uv run python -m regready.parse` | `data/units/` |
| Resolve cross-references | `uv run python -m regready.refs` | `data/refs/` |
| Build chunks | `uv run python -m regready.chunk` | `data/chunks/` |
| Embed chunks (needs the embedding server) | `uv run python -m regready.embed` | `data/vectors/` |
| Write the catalog: a plain-language note on what each article and annex covers (needs the LLM server) | `uv run python -m regready.catalog` | `data/catalog/` |
| Embed the catalog notes (needs the embedding server) | `uv run python -m regready.catalog --embed` | `data/catalog/` |
| Run and score retrieval | `uv run python -m regready.retrieve hybrid --rerank 20 --rewrite --lookup --links 5 --parent --groups --route` (also `bm25` or `dense`. `--rewrite`, `--links`, `--parent` and `--groups` need `--rerank`, and `--route` needs `--rewrite`. `dense` and `hybrid` need the embedding server, `--rerank` the reranker and `--rewrite` and `--route` the LLM server) | `eval/runs/` |
| Answer the eval questions (needs all three servers) | `uv run python -m regready.generate` (add `--fetch` for the hybrid mode, `--questions eval/held_out.toml` for the held-out set, `--tag` to keep repeated runs apart. `--no-route`, `--budget` and `--outside` are for experiments) | `eval/runs/` |

Extraction takes a few minutes and downloads docling's layout models on the first run. Embedding takes about 8 minutes on an M4 Pro, and the catalog about 35. Answer generation takes about 6 minutes, or about 12 in the hybrid mode. The other stages take seconds.

### Model servers

Start llama-server with the embedding model before the embed stage and any `dense` or `hybrid` retrieval run. The first run downloads the model (4.3 GB) from Hugging Face:

```bash
llama-server -m "$(uv run hf download Qwen/Qwen3-Embedding-4B-GGUF Qwen3-Embedding-4B-Q8_0.gguf --quiet)" --embedding --pooling last -c 8192 -b 8192 -ub 8192 --port 8081
```

Embedding all chunks takes about 8 minutes on an M4 Pro.

For `--rerank`, start the reranker in a second terminal (0.6 GB):

```bash
llama-server -m "$(uv run hf download ggml-org/Qwen3-Reranker-0.6B-Q8_0-GGUF qwen3-reranker-0.6b-q8_0.gguf --quiet)" --reranking -c 16384 -b 8192 -ub 8192 --port 8082
```

For answer generation, start the LLM in a third terminal (20.5 GB):

```bash
llama-server -m "$(uv run hf download ggml-org/Qwen3.6-35B-A3B-GGUF Qwen3.6-35B-A3B-Q4_K_M.gguf --quiet)" -c 32768 -np 1 --jinja --port 8083
```

The three servers use about 30 GB of memory together.

The parser checks its own output. It exits with an error if the structure of an act looks wrong.

## Chat front end

`web/` holds a Next.js chat app. It sends each question to a Python API (`src/regready/api.py`), which answers it as `regready.generate` does: with classic RAG by default, or in the hybrid mode when **Look up missing provisions** is on. The hybrid mode takes about three times as long, and marks each provision it looked up. Each `[n]` in an answer links to its source below the answer. Each source links to its article, annex or recital on EUR-Lex. Each question is answered on its own: earlier questions are not sent to the model.

The **Activity** button opens a panel with every step behind an answer: the router's topics, the first-stage search, the rewritten queries, the reranker's scores, reference links, each topic's ranking and catalog notes, the context cut to the word budget, the full prompt, any look-ups and the raw answer, each with its time. **Show activity** under an answer switches the panel to that question.

To start the three model servers, the API and the app with one command:

```bash
scripts/run-local.sh
```

The script checks that llama.cpp, uv and Node.js are installed and that the pipeline has built `data/`. It downloads the models on the first run, waits for each service to be ready, and writes logs to `data/logs/`. Once everything is up, it shows the API log in the terminal, with a trace of each question: the topics the router found, what retrieval found, what the model looked up, the citations, the time and the token counts. Press Ctrl-C to stop everything.

To start them one at a time instead, start the three model servers first, then the API:

```bash
uv run uvicorn regready.api:app --port 8000
```

Then, in another terminal, the app:

```bash
cd web && pnpm install && pnpm dev
```

Open http://localhost:3000. To use an API on another address, set `REGREADY_API_URL`.

## Run the checks

```bash
uv run ty check
```

```bash
uv run pytest
```

```bash
pnpm --dir web typecheck
```

[ty](https://docs.astral.sh/ty/) checks the Python types. Warnings fail the check too. The rule tests use small hand-made inputs and need no data. The corpus tests check the real pipeline output and are skipped until `data/` exists. GitHub Actions runs all three checks on every push to `main` and every pull request.

## Repository layout

| Path | Contents |
|---|---|
| `corpus/` | The five acts as PDFs from EUR-Lex |
| `corpus.md` | Source, version and known gaps for each act |
| `eval/` | The eval set and held-out set, their format and scoring rules, run records (`runs/`), frontier answers (`baselines/`), blind judge sheets and scores (`judge/`), hand labels (`labels/`) and the experiment log |
| `scripts/` | `run-local.sh`, which starts the model servers, API and chat app |
| `src/regready/` | One module per pipeline stage. Each module's docstring describes its output format. |
| `tests/` | Rule tests and corpus tests |
| `web/` | The chat front end (Next.js) |

## License

Apache License 2.0. See [LICENSE](LICENSE).
