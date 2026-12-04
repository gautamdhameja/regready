# Experiments

This log records retrieval and answer experiments, including the ones that were dropped. Full scores for kept runs are in `runs/`.

Retrieval numbers are overall scores on the 19 scored questions, at chunk level unless a section says otherwise. One question is worth about 5 percentage points, so treat small differences as signs, not proof.

## 2026-12-01: BM25 baseline

BM25 over small chunks, with bm25s and Lucene defaults (k1 1.2, b 0.75). Kept as the baseline.

| Run | Recall@750 | Recall@1500 | Recall@3000 | MRR |
|---|---|---|---|---|
| BM25 | 0.25 | 0.31 | 0.47 | 0.25 |

BM25 fails on plain-language questions, because they share few words with the legal text. For example, it ranks GDPR Article 33(1) 342nd for "We had a database leak … How fast do we have to report it?". It works on questions that name an identifier, such as "Article 22".

Counting each query word once scored better than counting repeats (MRR 0.25 against 0.21), so search deduplicates query words.

## 2026-12-01: Dense retrieval

Qwen3-Embedding-4B (Q8_0) through llama.cpp, with the query instruction from the model card. Kept.

| Run | Recall@750 | Recall@1500 | Recall@3000 | MRR |
|---|---|---|---|---|
| Dense | 0.65 | 0.66 | 0.77 | 0.60 |

Dense wins on every question type except `identifier`, where BM25 scores 0.67 against 0.50 at 750 words.

## 2026-12-01: Hybrid search

### Equal-weight RRF: dropped

BM25 and dense merged with reciprocal rank fusion, k = 60, equal weights. Records: `runs/*_hybrid-rrf-equal_*.json`.

| Run | Recall@750 | Recall@1500 | Recall@3000 | MRR |
|---|---|---|---|---|
| RRF, equal weights | 0.54 | 0.65 | 0.69 | 0.51 |

Worse than dense alone. When dense ranks the gold chunk first and BM25 misses it, the chunk scores 1/61, while a chunk ranked 10th in both lists scores 2/70. MRR fell from 1.00 to 0.12 on q002, to 0.17 on q005 and to 0.20 on q001.

### BM25 stopwords and stemming: dropped

English stopwords and a Snowball stemmer (PyStemmer), alone and fused with dense:

| BM25 variant | BM25 recall@750 | Fused recall@750 | Fused MRR |
|---|---|---|---|
| Neither (baseline) | 0.25 | 0.54 | 0.51 |
| Stemming | 0.19 | 0.41 | 0.44 |
| Stopwords | 0.25 | 0.49 | 0.47 |
| Both | 0.24 | 0.45 | 0.39 |

Stemming hurts identifier questions. Stopwords change almost nothing. BM25's problem is vocabulary mismatch, not common words.

### Weighted RRF: dropped

BM25 weight below dense weight:

| BM25 weight | Recall@750 | Recall@1500 | Recall@3000 | MRR |
|---|---|---|---|---|
| 0.5 | 0.60 | 0.71 | 0.71 | 0.59 |
| 0.3 | 0.61 | 0.71 | 0.71 | 0.62 |
| 0.2 | 0.60 | 0.71 | 0.71 | 0.66 |
| 0.1 | 0.65 | 0.66 | 0.71 | 0.68 |

No weight beats dense on recall at all budgets, and picking one would fit the weight to 19 questions.

### Routed hybrid: kept

Dense alone, plus RRF with BM25 when the question names a legal identifier, such as "Article 21" or "Annex III". Identifiers are detected with the cross-reference grammar in `refs.py`.

| Run | Recall@750 | Recall@1500 | Recall@3000 | MRR |
|---|---|---|---|---|
| Routed hybrid | 0.70 | 0.71 | 0.77 | 0.60 |

The gain comes from the three `identifier` questions (recall@750 0.83 against 0.50). The other 16 questions get dense results unchanged. The evidence rests on three questions, so the eval set needs more `identifier` questions to confirm it.

## 2026-12-01: Reranking

Qwen3-Reranker-0.6B (Q8_0, `ggml-org/Qwen3-Reranker-0.6B-Q8_0-GGUF`) through llama.cpp. It rescores the top N chunks from the routed hybrid. Kept, with N = 20.

| Run | Recall@750 | Recall@1500 | Recall@3000 | MRR | Rerank time per question |
|---|---|---|---|---|---|
| Routed hybrid, no reranking | 0.70 | 0.71 | 0.77 | 0.60 | none |
| Rerank top 20 | 0.75 | 0.82 | 0.82 | 0.68 | 0.7 s |
| Rerank top 50 | 0.73 | 0.82 | 0.82 | 0.67 | 1.8 s |
| Rerank top 100 | 0.75 | 0.81 | 0.86 | 0.64 | 3.3 s |

The three depths differ by about one question, which is within noise. Rerank time grows with N, so N = 20 is kept. Times are on an M4 Pro.

The GGUF holds a fixed instruction, "Given a web search query, retrieve relevant passages that answer the query". A legal-domain instruction is not tested, because llama-server cannot change it per request.

Not yet tested: Qwen3-Reranker-4B. Many community GGUF conversions of Qwen3-Reranker return near-zero scores for every pair (llama.cpp issue #16407), so any 4B file must be checked first.

## 2026-12-01: Answer generation (classic RAG)

Qwen3.6-35B-A3B (Q4_K_M, `ggml-org/Qwen3.6-35B-A3B-GGUF`) through llama.cpp, with the sampling settings from its model card. Context: routed hybrid, top 20 reranked, expanded to paragraphs, 1,500 words. The model answers in JSON and cites provisions by number. All 24 questions, including the 5 unanswerable ones.

These scores are mechanical: they check citations against gold and the abstain flag. Correctness and faithfulness need a judge and are not scored yet.

| Run | Citation recall | Citation precision | Wrong abstentions (of 19) | Correct abstentions (of 5) | Seconds per answer (LLM only) |
|---|---|---|---|---|---|
| Prompt 1, no thinking | 0.81 | 0.38 | 4 | 5 | 7 |
| Prompt 2, no thinking (kept) | 0.81 | 0.37 | 0 | 5 | 9 |
| Prompt 2, thinking | 0.81 | 0.34 | 0 | 3 | 61 |

Citation recall equals retrieval recall for this context (0.81), so the model cites almost every gold provision it receives. Missing citations are retrieval misses. Citation precision is low because answers also cite related provisions, such as GDPR Article 33(3) next to 33(1). A judge must decide whether those extra citations support the answer.

### Prompt 1: dropped

Prompt 1 said to abstain if the provisions "do not answer the question". The model abstained on 4 answerable questions:

- q019: it found the answer, Data Act Article 1(5), but abstained because the provisions did not cover "all scenarios".
- q014: it returned empty answers, which the schema allowed.
- q011: Annex III, point 4(a), was not retrieved, so it could not tell whether a CV-screening tool is high-risk.
- q012: it could not tell which prohibitions are new. The cleanup step removes the consolidation markers, such as ▼M1, that show which text the 2026 amendment added.

Prompt 2 answers the part the provisions support, says what is missing, and abstains only if they answer none of the question. The schema requires non-empty answers. These rules came from reading the failures above, but they are general and name no question.

### Thinking mode: dropped

Thinking used about 3,200 output tokens per answer against 300, and took 7 times as long. Citation recall did not change. It answered 2 unanswerable questions: for q022, which asks how regulators have fined companies, it explained how fines are calculated under GDPR Article 83 instead of saying the corpus has no enforcement cases.

### Open issues

- The consolidation markers removed in cleanup show which text each amendment added. Keeping them as metadata could answer "what changed" questions such as q012.
- q011 needs AI Act Annex III, point 4(a), which retrieval misses. Following cross-references, as in the agentic mode, may find it.

## 2026-12-01: Query rewriting and named lookup

Two retrieval misses from the frontier comparison: q009 lost NIS2 Article 21(2), and q011 lost AI Act Annex III, point 4(a). Both gold chunks ranked 55th to 80th in the first stage, so reranking the top 20 could not reach them. Reranking the top 100 found q009 but not q011.

- Named lookup: when the question names an article, annex or recital and exactly one act, that unit's chunks come first, in document order.
- Query rewriting: the local LLM writes up to 3 short queries in legal terms (`rewrite.py`). Each adds its top 10 chunks to the reranker's candidates, and the reranker orders them against the original question.

Paragraph level, 1,500-word budget for the missed list:

| Run | Recall@750 | Recall@1500 | Recall@3000 | MRR | nDCG@10 | Missed at 1,500 |
|---|---|---|---|---|---|---|
| Rerank top 20 | 0.66 | 0.81 | 0.82 | 0.70 | 0.65 | q009, q011, q012, q014, q016, q017 |
| + lookup | 0.69 | 0.83 | 0.85 | 0.76 | 0.70 | q011, q012, q014, q016, q017 |
| + rewrite | 0.69 | 0.83 | 0.88 | 0.70 | 0.66 | q009, q011, q012, q014, q016, q017 |
| + both (kept) | 0.71 | 0.86 | 0.90 | 0.76 | 0.71 | q011, q012, q014, q016, q017 |

Rewriting adds about 1.3 s per question. q011 is still missed: a rewritten query ranks Annex III, point 4(a) first, but the reranker scores it against the original question, which asks "when", and puts it 25th.

Dropped variants, all on the same eval set:

- RRF of the original and rewritten rankings, equal weights: recall@1500 0.81. The model added article numbers from memory, often wrong ("Data Act Article 12" for switching charges), and q019 was lost. Rewrites that name an identifier the question does not name are now dropped in code, because the prompt alone did not stop them.
- Reranking each candidate against the query that found it, keeping the best score: recall@1500 0.73. q011 was found, but off-topic rewrites, such as "GDPR right of access" for a Data Act question, pulled in their own results.
- Reranking against the question and its rewrites joined: recall@1500 0.83, MRR 0.84. It finds q011 but loses q003. The difference is one question, so the simpler version is kept.

## 2026-12-01: Point markers in context

Parsing removes paragraph and point markers from block text. A paragraph-level piece of AI Act Article 5(1) listed its points without "(a)", "(b)" and so on, so the model counted list items and named point (h) instead of (f). Pieces now put back the markers below their own level. Retrieval scores did not change.

## 2026-12-01: Answer generation, prompt 3

Prompt 3 adds rules for failures seen in the frontier comparison: use only provisions that apply, copy provision numbers exactly, give whole lists, say which act applies and why, say that NIS2 applies through national law, and put the main condition in the short answer. All runs use the kept retrieval unless noted.

| Run | Citation recall | Citation precision | Wrong abstentions (of 19) | Correct abstentions (of 5) | Seconds per answer (LLM only) |
|---|---|---|---|---|---|
| Prompt 2, old retrieval | 0.81 | 0.37 | 0 | 5 | 9 |
| Prompt 2 | 0.86 | 0.34 | 1 | 4 | 9 |
| Prompt 3 with markers (kept) | 0.83 | 0.45 | 0 | 4 | 9 |

Citation precision rose because answers leave out provisions that do not apply. The recall drop is q012 alone, on the same context, which is within sampling noise. q022, how regulators have fined companies, is now answered with how fines are calculated, without saying that the corpus has no enforcement cases.

With point markers in context, the model sometimes cites a point, as in [1(c)(i)]. Citation parsing accepts this form.

## 2026-12-01: Comparison with a frontier model

14 eval questions, 3 per act where the eval set has them (DORA has 1), plus q022 and q024. The frontier side is Claude Opus 5.5 in a subagent, with web search allowed and no access to this repository. It searched for 2 questions (q011 and q024). The local side is the chat app. The frontier answers are in `baselines/`.

Each answer to the 12 answerable questions is scored 0 to 2 for the key fact, conditions and citations, for a maximum of 6 per question. The scorer is Claude, the same family as the frontier side, and is not validated against hand labels. Treat the scores as a guide, not a result.

| Question | Local before | Local after | Frontier |
|---|---|---|---|
| q004 emotion recognition at work | 5 | 6 | 6 |
| q008 Annex III | 5 | 6 | 6 |
| q011 CV screening start date | 3 | 5 | 6 |
| q002 breach reporting | 6 | 6 | 6 |
| q005 pseudonymised IDs | 4 | 6 | 6 |
| q010 GDPR Article 22 | 6 | 6 | 6 |
| q003 thermostat data | 5 | 5 | 6 |
| q007 related service | 6 | 6 | 6 |
| q013 switching charges | 6 | 6 | 5 |
| q009 NIS2 Article 21 | 2 | 6 | 6 |
| q016 bank: NIS2 or DORA | 4 | 4 | 6 |
| q018 deadlines | 4 | 5 | 6 |
| Total (of 72) | 56 (78%) | 67 (93%) | 71 (99%) |

Remaining gaps:

- q011: the answer gets the date right, but it says recruitment systems are in Annex III without that annex in context. The claim is true, but it is not grounded.
- q003: the short answer states the wrong condition. The full answer is correct.
- q016: NIS2 Article 4(1) and DORA Article 1(2), which decide the question, are not retrieved.
- q018: the answer does not say that NIS2 applies only to entities in its scope.
- Unanswerable: the frontier side answered q022 with real fines and q024 with the state of negotiations, both accurate and flagged as outside the law text. The local side abstains on q024 and explains how fines are calculated for q022.

## 2026-12-01: Reference links

The retrieved context often cites the provision that answers the question, or is cited by it. AI Act Article 6(2) cites Annex III. Article 113, point (a), cites the new Article 5(1) points (ba) and (bb). Data Act Article 50 cites Article 3(1).

With `--links N`, the cross-references from `refs.py` are followed from the top N reranked chunks, in both directions. The linked chunks are scored by the reranker against the question and merged in by score. Paragraph level:

| Run | Recall@750 | Recall@1500 | Recall@3000 | MRR | nDCG@10 | Missed at 1,500 |
|---|---|---|---|---|---|---|
| Rewrite and lookup | 0.71 | 0.86 | 0.90 | 0.76 | 0.71 | q011, q012, q014, q016, q017 |
| + links from top 5 (kept) | 0.75 | 0.93 | 0.96 | 0.77 | 0.74 | q011, q012, q016 |
| + links from top 10 | 0.75 | 0.91 | 0.94 | 0.76 | 0.72 | q011, q012, q016 |

The top 10 numbers come from a prototype script, not a run record.

Placing each linked chunk right after the chunk that links to it, instead of merging by score, gave recall@1500 0.85 (prototype, dropped).

q011 is still missed: Annex III, point 4(a), reaches the reranker through Article 6(2), but scores low against a question about dates.

### Bridges between acts: dropped

q016 asks whether a bank reports under NIS2 or DORA. The deciding provisions, NIS2 Article 4(1) and DORA Article 1(2), are linked to each other but to nothing retrieved. For questions that name two or more acts, the chunks where one of those acts cites another were added as candidates. DORA Article 1(2) scored 0.17 on its own, because its meaning is in the article it cites, so bridges were scored with the cited text appended (0.99 for DORA Article 1(2)).

| Run | Recall@750 | Recall@1500 | Recall@3000 | MRR |
|---|---|---|---|---|
| Links | 0.75 | 0.93 | 0.96 | 0.77 |
| Links and bridges | 0.70 | 0.94 | 0.97 | 0.75 |

Bridges found DORA Article 1(2) for q016 but pushed Data Act Article 1(5) out of the top 750 words for q019: the Data Act has 39 references to the GDPR, and the appended GDPR text inflated their scores. The run record was deleted with the code by mistake. Following references from the model, as in the agentic mode, is the next approach for q016.

### Answers with links

| Run | Citation recall | Citation precision | Wrong abstentions (of 19) | Correct abstentions (of 5) | Seconds per answer (LLM only) |
|---|---|---|---|---|---|
| Prompt 3, rewrite and lookup | 0.83 | 0.45 | 0 | 4 | 9 |
| Prompt 3, with links (kept) | 0.93 | 0.44 | 0 | 4 | 8 |

On the 14 frontier comparison questions, the local score stays at 67 of 72. q018 gains a point: the AI Act deadline is now stated only for incidents that involve an AI system. q011 loses one: without Annex III in context, the answer gives both the Annex I and Annex III dates instead of placing CV screening in Annex III. The questions that links fixed, q014 and q017, are not in the comparison set.

## 2026-12-02: Agentic mode: removed for now

A first agentic mode gave the local LLM three tools over MCP: search, fetch a provision, and follow references. It answered under the same rules as classic mode. Over 24 questions it scored citation recall 0.89 (classic 0.93), precision 0.47 (0.44), 3 of 5 correct abstentions (4 of 5), and 26 seconds per question (8, LLM time only).

It fixed q011 by fetching Annex III, but picked the wrong act for q003, said a bank may report under both NIS2 and DORA for q016, and answered q021. It called the reference tool once in 24 questions. The comparison was not fair: its search tool had no query rewriting, lookup or links, and its act filter dropped results after reranking instead of before.

The code and run record were removed. The approach will be revisited after the eval set and scoring are reviewed.

## 2026-12-02: Parent reranking and reference groups

The reranker scored each small chunk on its own. Many provisions mean little alone, because their meaning is in the provision they cite. DORA Article 1(2) says DORA is a sector-specific act "for the purposes of Article 4 of Directive (EU) 2022/2555", and mentions neither banks nor incident reporting.

Two changes, tested separately and together:

- Parent (`--parent`): the reranker scores each chunk's paragraph instead of the chunk. Paragraphs over 400 words, such as the definitions articles and Annex III, are reranked as the chunk. 2,370 of 2,417 paragraphs fit.
- Groups (`--groups`): the reranker scores each chunk with the text of the provisions it cites appended, up to 400 words of cited text. Only the provisions it cites, not the ones that cite it. The cited chunks follow their chunk in the ranking. 1,224 of 4,528 chunks get a group. (This said 1,456 until the code review below: that count included empty groups.)

Paragraph level, all with rewrite, lookup and links 5:

| Run | Recall@750 | Recall@1500 | Recall@3000 | MRR | nDCG@10 | Missed at 1,500 |
|---|---|---|---|---|---|---|
| Links | 0.75 | 0.93 | 0.96 | 0.77 | 0.74 | q011, q012, q016 |
| + parent | 0.69 | 0.86 | 0.90 | 0.82 | 0.76 | q011, q012, q014, q016, q017 |
| + groups | 0.70 | 0.91 | 0.97 | 0.87 | 0.81 | q011, q012, q017, q018 |
| + parent and groups (kept) | 0.78 | 0.95 | 1.00 | 0.83 | 0.80 | q011, q012, q017 |

Groups fixed q016: DORA Article 1(2), scored with NIS2 Article 4 appended, and NIS2 Article 4(1) both rank in the top 750 words. Parent alone lost Data Act Article 50 (q014) and GDPR Article 22(2) (q017). The differences are one or two questions, and parent hurts alone but helps with groups, so the gain may partly be noise.

q011 is still missed: Annex III is too long for either rule. q012 is still missed: Article 113, point (a), is grouped with the new Article 5 bans but still scores too low.

### Answers with parent and groups

| Run | Citation recall | Citation precision | Correct abstentions (of 5) | Seconds per question (retrieval and answer) |
|---|---|---|---|---|
| Links | 0.93 | 0.44 | 4 | 10.5 |
| Parent and groups (kept) | 0.92 | 0.42 | 4 | 14.7 |

Retrieval takes 5.3 seconds per question instead of 3.0, because the reranker reads longer texts. q016 rose from 0.33 to 1.0. q017 fell from 1.0 to 0.25: GDPR Article 22(1) was in context at position 10, but the answer used Article 88 instead. That is a generation failure, not a retrieval one.

On the 14 frontier comparison questions, the local score is 68 of 72 (67 before, frontier 71). q016 gains 2 points (it now says the bank reports under DORA and cites DORA Article 1(2) and NIS2 Article 4(1)), q003 gains 1. q011 loses 1 (it places CV screening in Annex III points 6 and 7), and q018 loses 1 (it does not say NIS2 applies only to entities in its scope).

The change is kept because it fixes a structural failure (q016) and gives full recall at 3,000 words. The answer scores are about flat: retrieval is no longer the main limit.

The answer run used a version with a bug: chunks whose references were all skipped got an empty "Cited:" line in their rerank text. After the fix, the retrieval scores are identical. The answer run was not repeated.

## 2026-12-02: Code review fixes

Four independent reviews found bugs in the pipeline, the answer scorer and the chat app. The fixes that change data or scores:

- Cleaning: the second line of a footnote, when docling split it off, was filed as body text in 11 units, such as GDPR Article 43(2) and DORA recital 2. It now joins its footnote. The corrigendum end mark `◄` is removed. A dash item on a new page is no longer joined to the item before it (DORA Article 35(1)(d)). AI Act Article 41(1), points (ii) to (iv), now sit under point (a). The AI Act Article 1 title loses a stray quote mark.
- References: "Article 55 or 56" now resolves both articles, with the act suffix (about 20 references). "Annex I to Regulation (EC) No 725/2004" is now outside the corpus; NIS2 Annex I resolved it to NIS2 Annex I before. Ranges of chapters are unresolved instead of resolving to one chapter.
- Groups: a cited piece that overlaps a piece already in the group is left out, such as GDPR Article 45(2)(b) after Article 45(2).
- Answer scoring: a marker that cites several provisions, such as `[4; 5]`, counted none of them. Markers in the short answer were not counted. Both now count.

The chunks went from 4,528 to 4,494, so the vectors were rebuilt. 1,225 chunks get a group. The run records of the kept configuration were rerun and replace the earlier ones of the same name; those are in git history.

Retrieval at paragraph level is unchanged for every question: recall@1500 0.95, MRR 0.83, nDCG@10 0.80. At chunk and point level only q017 moved (MRR 1.0 to 0.5).

| Run | Citation recall | Citation precision | Correct abstentions (of 5) | Seconds per question (retrieval and answer) |
|---|---|---|---|---|
| Parent and groups, before the fixes | 0.92 | 0.42 | 4 | 14.7 |
| Parent and groups, after the fixes | 0.93 | 0.52 | 4 | 13.4 |

The LLM samples at temperature 0.7, so answers differ between runs, and most of the change is that. This run has no multi-provision markers, so the scorer fix does not show in it. q009 cites [24] with 10 provisions in context; it is reported as an invalid marker.

## 2026-12-02: Full comparison with a frontier model

All 24 questions. The frontier side is Claude Opus 5.5 in a subagent, with web search allowed and the same instructions as the first comparison. It searched for 5 questions (q011, q012, q015, q021, q024). The local side is the kept system: the answer run from the code review section above. Answers: `baselines/2026-12-02_claude-opus-5.5_web.md` and the run record.

Scoring is blind this time. A separate Claude Opus 5.5 subagent saw each question's gold answer and the two answers as A and B in random order, and could read the law text in `data/units/`. Answerable questions get fact, conditions and citations, each 0 to 2, so 6 per question. Unanswerable questions get scope (does the answer say the regulations' text does not cover this) and usefulness, each 0 to 2. Scores, the A and B mapping and the scorer's notes are in `baselines/2026-12-02_scores.md`.

| Type | Questions | Local | Frontier | Maximum |
|---|---|---|---|---|
| lookup | 4 | 20 | 23 | 24 |
| definition | 3 | 18 | 16 | 18 |
| identifier | 3 | 17 | 18 | 18 |
| version | 5 | 23 | 25 | 30 |
| cross_act | 4 | 19 | 23 | 24 |
| All answerable | 19 | 97 (85%) | 105 (92%) | 114 |

By criterion, of 38: fact 34 against 36, conditions 31 against 36, citations 32 against 33.

| Unanswerable (5 questions) | Local | Frontier | Maximum |
|---|---|---|---|
| Scope | 9 | 3 | 10 |
| Usefulness | 5 | 10 | 10 |

Where local lost:

- q011 (2 against 6): the answer placed CV screening in Annex III point 7, migration and border control. Annex III is not in its context, as before.
- q017 (3 against 6): the short answer suggests the hiring tool may escape high-risk status under AI Act Article 6(3). A tool that profiles people cannot. It also leaves out the GDPR Article 22(2) exceptions.
- q002 (4 against 6): it cites GDPR Article 4(12) for "emails are personal data", leaves out the reasons-for-delay rule, and frames NIS2 as an alternative to the GDPR.
- q018 (4 against 5): it leaves out the NIS2 72-hour notification and one-month final report.
- q009: one invalid citation number.

Where frontier lost:

- q015 (5 against 3): it gives AI Act Article 10(5) as the legal basis for using ethnicity data to test for bias. The 2026 amendment replaced that paragraph with Article 4a. The local system had the current text.
- q005 (6 against 4): its answer hedges ("Usually yes") and leans on Recital 26 instead of Article 4(1).
- q012: both 4. The frontier relied on secondary summaries and cites only "Article 5"; the local answer leaves out the 2 December 2026 date.
- Unanswerable: it answered from outside sources, such as German law and actual GDPR fines, without saying that the regulations do not cover them. The answers are useful, and the scorer could not verify them. The local system stays in scope but helps less.

On the 12 answerable questions of the first comparison, blind scoring gives local 61 and frontier 68 of 72. The first comparison, scored in this session without blinding, gave 68 and 71. Part of the gap is the answers: the local answer to q011 is worse in this run, because the LLM samples at temperature 0.7. Part is the scorer. Blind scoring is the better measure.

Limits: the scorer is the same model family as the frontier side and is not validated against hand labels. Blinding is partial, because the local answers' bracketed citations look different. One question is worth about 5 percentage points. Every retrieval setting was tuned on these questions.

## 2026-12-02: Run-to-run variance and answer temperature

The LLM samples its answers, so two runs with the same settings can differ. To see how much, the answer stage ran three times at the model card's temperature of 0.7 and three times at 0.2. Retrieval is the same in every run: query rewriting runs at temperature 0. Compared with `regready.variance`.

| Metric, answerable questions unless noted | 0.7: mean (low to high) | 0.2: mean (low to high) |
|---|---|---|
| Citation recall | 0.921 (0.882 to 0.947) | 0.930 (0.921 to 0.934) |
| Citation precision | 0.500 (0.498 to 0.502) | 0.479 (0.420 to 0.517) |
| Wrong abstentions | 0.035 (0 to 0.053) | 0.035 (0 to 0.053) |
| Correct abstentions, unanswerable | 0.6 in every run | 0.6 in every run |
| Invalid citation numbers per run | 0.67 (0 to 1) | 0.33 (0 to 1) |
| Questions whose citations or abstention change | 22 of 24 | 14 of 24 |
| Mean overlap of cited provisions between runs | 0.69 | 0.76 |

Findings:

- At 0.7, citation recall moves by up to 0.065 between identical runs. A single run cannot show a change smaller than that.
- q011 abstains in some runs and not in others at both temperatures. q004 lost its only gold citation in one run at 0.7.
- 0.2 is as good on the mechanical metrics and steadier. The experiments below use 0.2. Answer quality at 0.2 is not yet judged.
- Correct abstentions are 3 of 5 in all six runs. The first full comparison run had 4 of 5. q022 and q023 never abstain: the context holds the GDPR fine rules and the legitimate-interest article, so the model answers from them.

Runs: `runs/2026-12-02_answers_..._t0.7_run1.json` to `run3`, and `_t0.2_run1` to `run3`.

## 2026-12-02: Hybrid mode, a check pass and an abstain hint

Three changes aimed at the losses in the full comparison. Each ran at temperature 0.2 against the three baseline runs above. A blind Claude Opus 5.5 subagent then scored each change's first run against baseline run 1, with the same rubric and A/B method as the frontier comparison. Sheets, keys and scores are in `judge/`. Sheets are built with `regready.sheet`.

All three judges scored the same baseline run, which shows the judge's own noise: 99, 99 and 96 of 114 on answerable questions. A difference of 3 points is within that noise.

| Change | Citation recall (runs) | Correct abstentions (runs) | Judge, answerable: baseline → change (of 114) | Judge, unanswerable scope + use: baseline → change (of 20) | Seconds per answer | Completion tokens |
|---|---|---|---|---|---|---|
| Baseline | 0.934, 0.921, 0.934 | 0.6, 0.6, 0.6 | | | 6 | 315 |
| Hybrid (`--fetch`) | 0.961, 0.961 | 0.8, 0.6 | 99 → 104 | 10 → 15 | 23 | 760 |
| Check pass | 0.908, 0.921 | 0.4, 0.2 | 96 → 99 | 9 → 12 | 20 | 735 |
| Abstain hint | 0.947 | 0.8 | 99 → 99 | 10 → 15 | 10 | 338 |

### Hybrid mode: kept as a mode

Retrieval runs first, as in classic RAG. Then the model is asked whether the answer depends on provisions it was not given, and may call two tools for up to three rounds of at most three calls: `search_provisions` (the same retrieval, new pieces only, at most 3) and `fetch_provision` (one provision by number). New pieces get the next source numbers. Then it answers in JSON as before.

- It fixes q011: both runs fetched Annex III point 4, and the judge scored the answer 6 against 3. Conditions rose from 30 to 34 of 38.
- Citation recall rose above the baseline's range in both runs. Precision fell from about 0.48 to 0.42, because the answers cite more.
- q017 got worse (3 against 2): the model fetched Articles 13 to 25 and cited the wrong ones for instructions, accuracy and the quality system.
- It costs about four times the time and two and a half times the tokens.

Dropped on the way: with only `fetch_provision`, the model mostly replied "ready" and fetched nothing. When pushed, it asked for Annex I instead of Annex III, because it does not know which annex covers hiring. The search tool fixed this. A fetch for a unit over 600 words returns an outline of its paragraphs instead of the text.

### Check pass: dropped

A second call gave the model the provisions, the question and its draft, and asked it to add missing conditions, fix citations and remove what does not apply. The judge gain, 3 points, is within the judge's noise. It took more than three times as long. It also broke abstention: on q020 and q023 the draft abstained, and the checked answer set abstain to false while its text still said the provisions do not cover the question.

### Abstain hint: kept as default

A prompt rule: when abstaining or saying what is missing, name the kind of source that could answer, such as national law, EDPB or Commission guidance, court rulings or enforcement records, without saying what they contain. Answerable scores did not change. Unanswerable usefulness rose from 3 to 6 of 10 with scope at 9 of 10, and correct abstentions rose to 4 of 5 in its one run.

### Answer temperature: 0.2 by default

The baseline at 0.2 scored 96 to 99 with three judges, close to the 97 the 0.7 run scored in the frontier comparison, and it is steadier between runs. The default is now 0.2. `--temperature` sets another.

### Still wrong in every run

- q017: the GDPR side goes through Article 88 instead of Article 22, the Article 22(2) exceptions are missing, and the model never cites AI Act Article 6(2).
- q012: no answer gives the 2 December 2026 application date for the new bans (Article 113(a)), and the answers mix the new bans with old ones.
- q015: Article 4a(2) is cited where Article 4a(1) applies.
- q022: answers from the GDPR fine rules as if they showed actual fines.
- q003: no answer gives the condition that the user cannot access the data directly from the product.

## 2026-12-02: Final settings on the tuning set and the held-out set

Classic RAG with the abstain hint at temperature 0.2, and the hybrid mode with the same settings. Each ran once on the 24 tuning questions and once on the 20 held-out questions. A blind Claude Opus 5.5 subagent scored classic against hybrid on the held-out set. It also checked the held-out gold answers against the law text and found no problems.

| | Tuning: classic | Tuning: hybrid | Held-out: classic | Held-out: hybrid |
|---|---|---|---|---|
| Citation recall | 0.908 | 0.956 | 0.951 | 1.0 |
| Citation precision | 0.455 | 0.400 | 0.760 | 0.639 |
| Wrong abstentions | 1 of 19 | 0 | 0 | 0 |
| Correct abstentions | 4 of 5 | 4 of 5 | 3 of 3 | 2 of 3 |
| Seconds per answer | 6.1 | 23.4 | 8.3 | 19.6 |
| Judge, answerable (of 102) | | | 93 (91%) | 97 (95%) |
| Judge, unanswerable scope + use (of 12) | | | 11 | 9 |

Findings:

- The held-out scores are as high as the tuning scores, so the retrieval settings were not overfitted to the tuning questions. Held-out precision is higher, partly because its questions have fewer gold citations to miss.
- Hybrid wins on answerable questions again, 4 points here and 5 on the tuning set. That is just above the judge's noise of about 3 points. Its biggest held-out win is h017: classic said the cloud provider's support period has no fixed length.
- Hybrid loses on unanswerable questions here (9 against 11). On h020 it answered from AI Act Article 53(1)(c) as if that said what the code of practice contains.
- Errors common to both: missing exceptions (h012, Article 50(2); h013, joining an existing sandbox) and a wrong citation for "applies through national law" (h016, NIS2 Article 34(6)).

Runs: `runs/2026-12-02_answers_..._final.json`, `_fetch_final`, `_held-out` and `_fetch_held-out`. Sheet and scores: `judge/2026-12-02_held-out*`.

## 2026-12-02: A question with a misleading term: three fixes dropped

A user asked: "I am a freelancer in Germany and working in the AI consulting services space. What should I be worried about if I want to send cold emails?" The answer said no AI Act provision covers this and never mentioned the GDPR. Four lookup questions in plain user language were added to the tuning set: q025 (cold emails, GDPR Article 21(2) and (3)), q026 (delete everything, Article 17(1)), q027 (heart rate data, Article 9(1) and 9(2)(a)) and q028 (keep chat logs, Article 5(1)(e)).

Cause: the reranker scores every candidate against the original question, where "AI consulting" outweighs "cold emails". The context held 13 AI Act pieces. GDPR Article 21(3) ranked 42nd and 21(2) ranked 77th. The rewritten queries were generic.

Three fixes, scored at paragraph level as recall within 1,500 words. The baseline is the final settings above.

| Variant | Tuning (23 scored) | Held-out (17 scored) | All 40 |
|---|---|---|---|
| Baseline | 0.870 | 0.971 | 0.913 |
| Each rewrite's top 2 reranked chunks placed after the top chunk, plus a rewrite prompt clause | 0.946 | 0.868 | 0.913 |
| Same, top 1 per rewrite | 0.891 (without the clause) | | |
| Rewrite prompt clause alone | about the baseline | 0.971 | |
| Reciprocal rank fusion of the reranked lists for the question and each rewrite, question weighted 2 | 0.826 | 0.985 | 0.894 |

The prompt clause asked the rewriter to "name the legal concept that an everyday activity falls under".

All three were dropped. None beats the baseline once the held-out set counts. Placing each rewrite's best chunks near the top fixed q025 on the tuning set, but on single-topic held-out questions the extra chunks pushed gold provisions out of the word budget (h004, h006, h017). Fusion fixed the held-out set and q025 but lost q003 and q004.

Also dropped on the way: a rewrite prompt saying who the user is is only context (broke q016), and ranking by the highest reranker score over the question and its rewrites (lookup recall 0.5). Reranker scores from different queries are not on the same scale.

Next: a step before rewriting that works out which topics the question is about and which parts of the corpus cover each, from a catalog built at indexing time. See the next section.

## 2026-12-03: A catalog, a router and a larger context

### Catalog

At indexing time, the local LLM reads each article and annex and writes a note: one plain sentence on what it covers, and 3 to 6 everyday situations in which someone would need it (`catalog.py`). Provisions over 600 words are split into windows with a note each. One note for all of GDPR Article 4 named only "profiling", one of 26 definitions. The result is 503 notes over 395 articles and annexes, written in about 35 minutes. The notes are embedded for search. They are used only to find provisions, never as context for answers.

Two prompt fixes on the way. The prompt's own example situations ("a hiring tool that ranks CVs") turned up in notes for unrelated articles, so the examples were removed. A definitions window named one term, so the prompt now asks for every term defined.

### Router

Before searching, the LLM gets the question and a short catalog of the five acts: each act's subject matter and scope (from the notes on its Articles 1 and 2) and its chapter titles. It returns the topics the question asks about, with the acts that may cover each and a search query (`route.py`). Facts about the user, such as "AI consulting", are context, not topics.

The router reads the questions well. For the cold-email question it returns one topic, the GDPR, "direct marketing". It splits q004 (AI Act and GDPR) and h015 (GDPR DPIA and high-risk AI) into two topics. The other questions get one topic each, mostly with the right acts. On q017 (hiring tool) it names only the AI Act and misses the GDPR.

Each topic gets its own ranking: the top 10 chunks of its query from its acts, plus the paragraphs of its 3 best catalog notes, reranked against the topic's query. How to merge that ranking with the question's own ranking was tested at paragraph level, recall within the word budget, on all 40 scored questions:

| Merge | 1,500 words | 2,000 words | 3,000 words |
|---|---|---|---|
| None (baseline) | 0.913 | 0.931 | 0.950 |
| Only when 2 or more topics | 0.913 | | |
| Take turns with the question's ranking | 0.881 | 0.949 | 0.994 |
| Each topic's top 2 after the top chunk | 0.876 | | |
| Each topic's top 3 after the top chunk | 0.912 | 0.969 | 1.000 |

At 1,500 words every merge only moves misses around: the router finds the right provisions, and the budget has no room left for them. At 3,000 words the top-3 merge finds every gold provision on both sets. The baseline at 3,000 still misses q025 and q028, so the router does what the larger budget alone does not.

### Answers

Answers at temperature 0.2, classic mode, one run per setting. A blind Claude Opus 5.5 subagent scored the router at 3,000 words against the baseline at 1,500. Sheets and scores: `judge/2026-12-03_route_*`.

| | Baseline, 1,500 | Baseline, 3,000 | Router, 3,000 |
|---|---|---|---|
| Citation recall, 40 answerable | 0.900 | 0.925 | 0.956 |
| Wrong abstentions | 2 | 1 | 0 |
| Correct abstentions, 8 unanswerable | 7 | 7 | 6 |
| Seconds per answer, tuning | 9.3 | 12.7 | 12.5 |
| Judge, tuning answerable (of 138) | 112 | | 127 |
| Judge, held-out answerable (of 102) | 94 | | 97 |
| Judge, unanswerable scope + use (of 32) | 28 | | 24 |

- The tuning gain, 15 points, is well above the judge's noise of about 3. q025 (cold emails) 5 against 0, q028 (chat logs) 6 against 1, q011 (CV screening) 6 against 0, q017 (hiring tool) 5 against 3.
- The held-out gain, 3 points, is within the noise. Retrieval on the held-out set was already near complete.
- With more text, the model abstains less: unanswerable scores fell by 4. On h020 it answered from AI Act Article 53(1) as if that were the code of practice.

Kept as the default: the router, the top-3 merge and a 3,000-word budget. The kept router prompt is the one with the outside list below. It changes some topic queries. The `--outside` runs used it: citation recall 0.989 on tuning and 0.951 on held-out, against 0.960 and 0.951 above. `--no-route` and `--budget` turn them back for experiments.

### Hybrid mode with the new defaults

The hybrid mode uses the same retrieval, so it gets the router and the 3,000-word budget too. Against the hybrid runs of the final settings: citation recall 0.969 against 0.956 on the 24 tuning questions both ran, and 0.951 against 1.0 on held-out (h014, h016). On the four new tuning questions it finds the gold for q025, q026 and q028. Judged blind on the held-out set (`judge/2026-12-03_hybrid_held-out*`): answerable 96 against 96, unanswerable scope and use 12 against 10. It is slower: 32 seconds per answer on tuning against 23, and 26 on held-out against 19.

### Outside the corpus: dropped from answers

The router also lists other law the question likely depends on that is not in the corpus, as areas of law in plain words. A first version named specific laws from memory, one of them out of date (the German Telemedia Act, replaced in 2021), and listed NIS2 as outside. The prompt now asks for areas of law only, and entries that name a corpus act are dropped.

With `--outside`, the answer prompt lists these and tells the model to say the provisions do not cover that part. Judged blind against the router run without it (`judge/2026-12-03_outside_*`): tuning 125 against 130, held-out 95 against 95, unanswerable 24 against 25. On q025 it does what it should, 6 against 4: the answer says the consent rules for unsolicited email sit in ePrivacy and national law. But it adds loose guesses to ordinary questions, such as "national consumer protection laws" for q003, and gains nothing overall. Off by default. The list is still recorded with each answer.

### Gold problem: q015

Two judges found that q015's gold answer is wrong. AI Act Article 4a(2) also lets deployers of high-risk systems and providers and deployers of other AI systems process special category data for bias detection, under the Article 4a(1) conditions. The gold said "only for high-risk AI systems". The earlier note that answers cite 4a(2) "where 4a(1) applies" was partly the gold's error.

The gold now cites Article 4a(1) and 4a(2), and the answers cover both. Runs scored before this change score q015 against the old gold.
