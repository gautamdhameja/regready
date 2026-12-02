"""Embedding rules that need no model server."""

import json

import numpy as np
import pytest

from regready import embed
from regready.embed import HF_PATH, query_prompt


def test_model_identity_is_read_from_the_cache_path():
    path = ("/Users/x/.cache/huggingface/hub/models--Qwen--Qwen3-Embedding-4B-GGUF/"
            "snapshots/f4602530/Qwen3-Embedding-4B-Q8_0.gguf")
    m = HF_PATH.search(path)
    assert m is not None
    assert (m["owner"], m["name"], m["revision"], m["file"]) == (
        "Qwen", "Qwen3-Embedding-4B-GGUF", "f4602530", "Qwen3-Embedding-4B-Q8_0.gguf")


def test_qwen_query_prompt_follows_the_model_card():
    prompt = query_prompt({"repo": "Qwen/Qwen3-Embedding-4B-GGUF"})
    assert prompt.startswith("Instruct: ")
    assert prompt.endswith("\nQuery:{query}")


def test_unknown_model_has_no_query_prompt():
    with pytest.raises(ValueError):
        query_prompt({"repo": "someone/other-embedding"})


MODEL = {"repo": "Qwen/Qwen3-Embedding-4B-GGUF", "revision": "f4602530", "file": "Qwen3-Embedding-4B-Q8_0.gguf"}


def vectors_dir(tmp_path, monkeypatch, chunks_text="chunk"):
    """A vector directory built by MODEL from a chunk file."""
    chunks = tmp_path / "blocks.jsonl"
    chunks.write_text(chunks_text)
    monkeypatch.setattr(embed, "CHUNKS", chunks)
    (tmp_path / "meta.json").write_text(json.dumps({"model": MODEL, "chunks_sha256": embed.sha256(chunks)}))
    np.save(tmp_path / "vectors.npy", np.ones((1, 2), dtype=np.float32))
    return tmp_path


def test_vectors_from_another_model_are_refused(tmp_path, monkeypatch):
    directory = vectors_dir(tmp_path, monkeypatch)
    monkeypatch.setattr(embed, "server_model", lambda server: {**MODEL, "revision": "0000000"})
    with pytest.raises(ValueError, match="server runs"):
        embed.DenseIndex(directory)
    monkeypatch.setattr(embed, "server_model", lambda server: MODEL)
    assert embed.DenseIndex(directory).vectors.shape == (1, 2)


def test_vectors_from_other_chunks_are_refused(tmp_path, monkeypatch):
    directory = vectors_dir(tmp_path, monkeypatch)
    embed.CHUNKS.write_text("changed chunk")
    with pytest.raises(ValueError, match="other chunks"):
        embed.DenseIndex(directory)
