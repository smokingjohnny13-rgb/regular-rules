# ATO Benchmarks — JSON payload size

**Status:** Small reproducible experiment, not a model benchmark.  
**Method:** Python standard library; deterministic synthetic records.  
**Run:** `python benchmarks/ato_json_benchmark.py`

## What is measured

The script generates records for a fictional import-cost workflow. Each record has the same ten fields and values in every representation.

It compares:
1. **Standard JSON:** Python `json.dumps` defaults (spaces after separators; no pretty indentation).
2. **Minified JSON:** the same JSON values and field names, serialized with compact separators `(",", ":")`.
3. **Minified JSON + short keys:** the same values with a documented, reversible key mapping, then compact serialization.

The script measures UTF-8 payload bytes and verifies that every representation parses and that expanding abbreviated keys reproduces the original records exactly.

## Results

Results from running the included script with Python 3.13.5:

| Records | Standard JSON (bytes) | Minified JSON (bytes) | Minified + short keys (bytes) | Whitespace saved | Total saved |
|---:|---:|---:|---:|---:|---:|
| 1 | 300 | 281 | 183 | 6.33% | 39.00% |
| 10 | 2,985 | 2,786 | 1,806 | 6.67% | 39.50% |
| 100 | 29,864 | 27,865 | 18,065 | 6.69% | 39.51% |

**Interpretation:** Removing optional separator spaces reduced payload size by about 6.3–6.7% in this sample. Using compact serialization plus the explicit short-key mapping reduced it by about 39.0–39.5% versus standard JSON.

These figures are specific to this synthetic schema and data. Different field names, values, nesting, and repetition will produce different results.

## Integrity checks

The script asserts that:
- standard JSON parses to the original records;
- minified JSON parses to the original records;
- abbreviated JSON can be expanded back to records exactly equal to the originals.

A successful run prints a `PASS` message. The check establishes serialization and mapping integrity for this test fixture; it is not a formal security audit or proof for arbitrary schemas.

## What this benchmark does not prove

- **Token savings:** UTF-8 bytes are not model tokens. Tokenization varies by model and tokenizer. No token-count claim is made.
- **Latency or compute savings:** payload size alone does not establish end-to-end latency, CPU, memory, or energy improvements.
- **Quality:** this is a serialization test, not an evaluation of model output quality.
- **Universal savings:** the sample is synthetic and deliberately uses repeated long field names. Results will vary by workload.

To measure token impact in a real deployment, compare equivalent payloads with the exact tokenizer used by the target model. Keep the same data, schema semantics, and task; record token counts, latency, validation failures, retries, and output quality.

## When to use short keys

Use abbreviated keys only when both producer and consumer share an explicit schema or versioned mapping. Keep canonical field names at public API boundaries unless the API contract itself defines short names. Prefer readable names in logs, documentation, debugging output, and user-facing communication when compactness is not material.

The mapping in the benchmark script is a local test fixture, not a universal ATO key dictionary.
