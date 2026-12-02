"""Embedding rules that need no model server."""

import pytest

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
