"""Rerank retrieved chunks with a local cross-encoder.

An embedding model encodes the question and each chunk separately and
compares the two vectors. A cross-encoder reads the question and one chunk
together and scores how well the chunk answers the question. That is more
accurate but much slower, so it only rescores the top candidates from the
first-stage retriever.

Qwen3-Reranker scores a pair as the probability that the answer to "Does
the Document meet the requirements of the Query?" is "yes". Its GGUF file
holds the prompt template, with the instruction "Given a web search query,
retrieve relevant passages that answer the query". llama-server offers no
way to change it per request.

Start the server:

  llama-server -m <path to .gguf> --reranking -c 16384 -b 8192 -ub 8192 --port 8082
"""

import json
from urllib.request import Request, urlopen

from regready.embed import server_model

SERVER = "http://127.0.0.1:8082"


class Reranker:
    def __init__(self, server: str = SERVER):
        self.server = server
        self.model = server_model(server)

    def scores(self, query: str, texts: list[str]) -> list[float]:
        """Relevance of each text to the query, between 0 and 1."""
        body = json.dumps({"query": query, "documents": texts}).encode()
        request = Request(f"{self.server}/v1/rerank", body, {"Content-Type": "application/json"})
        results = json.load(urlopen(request))["results"]
        scores = [0.0] * len(texts)
        for r in results:
            scores[r["index"]] = r["relevance_score"]
        return scores

    def score_ids(self, query: str, ids: list[int], texts: list[str]) -> dict[int, float]:
        """Reranker score of each candidate, by index into texts."""
        return dict(zip(ids, self.scores(query, [texts[i] for i in ids]))) if ids else {}


def by_score(scores: dict[int, float]) -> list[int]:
    """Candidate indexes, best score first. Ties keep their order."""
    return sorted(scores, key=lambda i: -scores[i])
