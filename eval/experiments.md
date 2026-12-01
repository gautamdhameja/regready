# Experiments

This log records retrieval experiments, including the ones that were dropped. Full scores for kept runs are in `runs/`.

All numbers are overall scores at chunk level, on the 19 scored questions. One question is worth about 5 percentage points, so treat small differences as signs, not proof.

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
