<table align="center"><tr><td><img src="assets/logo.webp" alt="llm-eval-kit logo" width="96"></td><td>

# llm-eval-kit

**Score LLM answers. Flag the leaks.**

</td></tr></table>

<p align="center"><img src="assets/banner.png" alt="llm-eval-kit banner" width="100%"></p>

<p align="center">
  <img src="https://github.com/vivekghodekar001/llm-eval-kit/actions/workflows/ci.yml/badge.svg" alt="CI">
  <img src="https://img.shields.io/badge/python-3.11-blue" alt="Python 3.11">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT">
  <a href="https://llm-eval-kit.vercel.app"><img src="https://img.shields.io/badge/live-demo-brightgreen" alt="Live demo"></a>
</p>

<p align="center">🚀 <strong>Live demo:</strong> <a href="https://llm-eval-kit.vercel.app">https://llm-eval-kit.vercel.app</a></p>

## Overview

An evaluation harness for LLM outputs: exact-match and token-F1 against human gold answers, plus PII/unsafe-content flagging. Benchmarked on 200 real SQuAD validation questions, where extractive baselines score low by design — the harness measures that gap honestly.

## Highlights

- Exact-match + token-F1 against SQuAD gold answers
- PII and unsafe-content checks
- Token-overlap highlighting in the demo
- Downloadable JSON evaluation reports
- Input-first: enter your own question, expected answer, and response to score

## Architecture

```mermaid
flowchart LR
  A[Model response] --> B[Exact match]
  A --> C[Token F1]
  A --> D[PII / safety scan]
  B --> E[Report]
  C --> E
  D --> E
```

## Dataset

| Field | Value |
| --- | --- |
| Name | SQuAD validation (first 200) |
| Source | https://huggingface.co/datasets/rajpurkar/squad |
| Size | 200 |
| Notes | Real Wikipedia reading-comprehension questions with human-written gold answers. |

## Results (measured on held-out real data)

| Metric | Value |
| --- | --- |
| First-sentence token-F1 | 0.068 |
| Keyword-sentence token-F1 | 0.101 |
| Exact match (both) | 0.0 |
| Questions | 200 |

## Quickstart

```bash
git clone https://github.com/vivekghodekar001/llm-eval-kit.git
cd llm-eval-kit
pip install -r requirements.txt pytest
python -m pytest -q
PYTHONPATH=src python scripts/run_demo.py
```

## Usage

```python
from llmeval.core import evaluate_response
print(evaluate_response(response, expected="Denver Broncos"))
```

## Project structure

```text
llm-eval-kit/
├── src/llmeval/        # core logic (dataset loaders, models, evaluation)
├── scripts/run_demo.py    # end-to-end demo on the real dataset
├── tests/test_core.py     # offline unit tests (no network)
├── index.html             # live interactive demo
├── assets/                # logo + banner
└── Dockerfile             # containerized run
```

## Design

The live demo uses a **Brutalist evaluation lab with bento scorecards** interface: a compact tabbed app shell (tool first, results and methods one tap away) so the working tool fits the viewport with minimal scrolling.

## Limitations

Lexical metrics are strict: paraphrases with correct meaning can score low. Pair with human review for production use.

## Roadmap

- Expand automated tests around edge cases
- Add dataset versioning notes when upstream data changes
- Benchmark against one additional baseline

---
<p align="right"><sub>Trained and tested on a real public dataset · metrics measured on held-out data</sub></p>
