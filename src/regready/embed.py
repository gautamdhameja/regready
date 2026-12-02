"""Embed chunks with a local embedding model, and search them.

The model runs in llama-server, which serves an OpenAI-compatible API. For
Qwen3-Embedding, start it with the settings from the model card:

  llama-server -m <path to .gguf> --embedding --pooling last \\
      -c 8192 -b 8192 -ub 8192 --port 8081

Input:  data/chunks/blocks.jsonl (see chunk.py)
Output: data/vectors/<model file stem>/vectors.npy and meta.json

vectors.npy holds one float32 row per chunk, in the order of blocks.jsonl,
normalised to length 1. So the dot product of two rows is their cosine
similarity.

meta.json records where the vectors came from. The model is read from the
server, not from a setting, so the record cannot name the wrong model:

  model           Hugging Face repo, revision and file, quantization, and
                  llama_cpp: the llama.cpp build that computed the vectors
  query_prompt    how queries are wrapped before they are embedded
  chunks_sha256   hash of the chunk file the vectors belong to
  count, dims, seconds, created_at

Vectors from different models are never mixed. Each model file gets its own
directory, and search refuses vectors whose repo, revision or file differs
from the model the server runs. Embedding another revision of the same file
replaces the old vectors.

Run: uv run python -m regready.embed
"""

import hashlib
import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen

import numpy as np
from openai import OpenAI

SERVER = "http://127.0.0.1:8081"
CHUNKS = Path("data/chunks/blocks.jsonl")
VECTORS_DIR = Path("data/vectors")
BATCH = 32  # chunks per request

# How each model family expects queries. Documents are embedded as they are.
# Qwen3-Embedding: the format from its model card. The card reports that a
# task instruction on the query side adds 1% to 5% in retrieval.
QUERY_PROMPTS = {
    "Qwen/Qwen3-Embedding": "Instruct: Given a question about EU digital regulation, "
                            "retrieve the legal provisions that answer it\nQuery:{query}",
}

# A Hugging Face cache path: .../models--<owner>--<name>/snapshots/<revision>/<file>
HF_PATH = re.compile(r"models--(?P<owner>[^/]+?)--(?P<name>[^/]+)/snapshots/(?P<revision>[^/]+)/(?P<file>[^/]+)$")


def server_model(server: str = SERVER) -> dict:
    """The model llama-server is running, read from its /props endpoint."""
    props = json.load(urlopen(f"{server}/props"))
    m = HF_PATH.search(props["model_path"])
    if not m:
        raise ValueError(f"model is not in the Hugging Face cache: {props['model_path']}")
    return {"repo": f"{m['owner']}/{m['name']}", "revision": m["revision"], "file": m["file"],
            "quantization": props["model_ftype"], "llama_cpp": props["build_info"]}


def query_prompt(model: dict) -> str:
    for prefix, prompt in QUERY_PROMPTS.items():
        if model["repo"].startswith(prefix):
            return prompt
    raise ValueError(f"no query prompt for {model['repo']}")


def embed(texts: list[str], server: str = SERVER) -> np.ndarray:
    """Normalised embeddings, one row per text."""
    client = OpenAI(base_url=f"{server}/v1", api_key="local")
    rows = []
    for start in range(0, len(texts), BATCH):
        response = client.embeddings.create(model="local", input=texts[start:start + BATCH])
        rows.extend(item.embedding for item in response.data)
    vectors = np.array(rows, dtype=np.float32)
    return vectors / np.linalg.norm(vectors, axis=1, keepdims=True)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class DenseIndex:
    """Chunk vectors of one model, searched by cosine similarity."""

    def __init__(self, directory: Path, server: str = SERVER):
        self.meta = json.loads((directory / "meta.json").read_text())
        if self.meta["chunks_sha256"] != sha256(CHUNKS):
            raise ValueError(f"{directory} was built from other chunks: run embed again")
        self.vectors = np.load(directory / "vectors.npy")
        self.server = server
        running = server_model(server)
        if {k: running[k] for k in ("repo", "revision", "file")} != {k: self.meta["model"][k] for k in ("repo", "revision", "file")}:
            raise ValueError(f"server runs {running['file']}, but the vectors come from {self.meta['model']['file']}")

    def search(self, query: str, depth: int) -> list[int]:
        """Indexes of the most similar chunks, best first."""
        [q] = embed([self.meta["query_prompt"].format(query=query)], self.server)
        scores = self.vectors @ q
        return [int(i) for i in np.argsort(-scores)[:depth]]


def main() -> None:
    model = server_model()
    out = VECTORS_DIR / Path(model["file"]).stem
    out.mkdir(parents=True, exist_ok=True)
    texts = [json.loads(line)["text"] for line in open(CHUNKS)]
    print(f"Embedding {len(texts)} chunks with {model['repo']}/{model['file']}")
    started = time.perf_counter()
    vectors = embed(texts)
    seconds = round(time.perf_counter() - started)
    # Remove the old meta.json first and write the new one last, so a crash in
    # between leaves vectors that DenseIndex refuses to load.
    (out / "meta.json").unlink(missing_ok=True)
    np.save(out / "vectors.npy", vectors)
    meta = {
        "model": model,
        "query_prompt": query_prompt(model),
        "chunks_sha256": sha256(CHUNKS),
        "count": len(vectors),
        "dims": vectors.shape[1],
        "seconds": seconds,
        "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }
    (out / "meta.json").write_text(json.dumps(meta, indent=2) + "\n")
    print(f"Wrote {out} in {seconds} s")


if __name__ == "__main__":
    main()
