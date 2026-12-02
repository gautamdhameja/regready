"""Rewrite a question as search queries in the vocabulary of the acts.

Users ask in their own words ("CV-screening tool"), while the acts use
legal terms ("recruitment or selection of natural persons ... to analyse
and filter job applications"). Dense search misses some of these matches.
The local LLM writes 1 to 3 short queries in legal terms, one per part of
the question, and each query adds its own top chunks to the candidates the
reranker sees (see retrieve.build).

The model sometimes adds article numbers from its own memory, and they are
often wrong. A query that names a unit the question does not name, such as
an article, annex or point, is dropped. Units are compared by kind and
number, so "Article 29" matches a question that names "Article 29(1)". The
check finds identifiers written as the acts write them, with a capital
letter, such as "Annex III".

Uses the LLM server (see generate.py), with thinking off and temperature 0,
so the same question gives the same queries.
"""

import json

from openai import OpenAI

from regready.embed import server_model
from regready.refs import REFERENCE, read_chain, split_ident

SERVER = "http://127.0.0.1:8083"
MAX_QUERIES = 3

PROMPT = """Rewrite the user's question about EU digital regulation (AI Act, GDPR, DORA, NIS2, Data Act) as search queries for the text of those acts.

Write 1 to 3 short queries. Cover each distinct part of the question with its own query. Use the words the legislation would use, not the user's words. Name the act if the question names it or it is clear which act applies. Keep any article, annex or recital number the user gives, but never add one the user did not give. Write plain text, without quotes or search operators."""

SCHEMA: dict[str, object] = {
    "type": "object",
    "properties": {
        "queries": {"type": "array", "items": {"type": "string", "minLength": 1},
                    "minItems": 1, "maxItems": MAX_QUERIES},
    },
    "required": ["queries"],
}


def identifiers(text: str) -> set[tuple[str, str]]:
    """The units a text names, as (kind, number), such as ("article", "29")
    for "Article 29(1)" and ("point", "a") for "point (a)"."""
    return {(kind, split_ident(ident)[0] or ident.strip("()"))
            for m in REFERENCE.finditer(text) for group in read_chain(m.group("chain"))
            for kind, items in group.items() for item in items for ident in item[1:]}


def keep(queries: list[str], question: str) -> list[str]:
    """Queries without quotes, minus any that name an identifier the
    question does not."""
    given = identifiers(question)
    return [q.replace('"', "") for q in queries if identifiers(q) <= given]


class Rewriter:
    def __init__(self, server: str = SERVER):
        self.client = OpenAI(base_url=f"{server}/v1", api_key="local")
        self.model = server_model(server)

    def __call__(self, question: str) -> list[str]:
        response = self.client.chat.completions.create(
            model="local",
            messages=[{"role": "system", "content": PROMPT}, {"role": "user", "content": question}],
            response_format={"type": "json_schema", "json_schema": {"name": "queries", "schema": SCHEMA}},
            temperature=0, max_tokens=300,
            extra_body={"chat_template_kwargs": {"enable_thinking": False}},
        )
        content = response.choices[0].message.content
        if content is None:
            raise RuntimeError("The LLM returned no queries.")
        return keep(json.loads(content)["queries"], question)
