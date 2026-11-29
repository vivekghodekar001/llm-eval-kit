<p align="center"><img src="assets/banner.png" alt="llm-eval-kit banner" width="100%"></p>

<h1 align="center">llm-eval-kit</h1>
<p align="center"><b>A lightweight LLM output evaluation harness — exact-match, token-F1, and safety/quality checks with an aggregate score report.</b></p>

<p align="center">
  <a href="https://github.com/vivekghodekar001/llm-eval-kit/actions/workflows/ci.yml"><img src="https://github.com/vivekghodekar001/llm-eval-kit/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <img src="https://img.shields.io/badge/python-3.11-blue" alt="Python 3.11">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
  <a href="https://llm-eval-kit.vercel.app"><img src="https://img.shields.io/badge/demo-live-brightgreen" alt="Live demo"></a>
</p>

<p align="center">🚀 <b>Live demo:</b> <a href="https://llm-eval-kit.vercel.app">https://llm-eval-kit.vercel.app</a></p>

## Features
- Normalized exact-match and token-level F1 against expected answers
- Safety/quality checks: email and phone-like PII patterns, empty and excessive-length responses
- Per-sample report plus aggregate means and flagged-response count
- Bundled sample prompt/response pairs, including one deliberate PII leak

## Architecture
```text
samples (prompt, expected, response)
   ├─► exact-match ──┐
   ├─► token-F1 ─────┼─► per-sample rows ─► aggregate report (JSON)
   └─► safety checks ┘
```

## Quickstart
```bash
git clone https://github.com/vivekghodekar001/llm-eval-kit.git
cd llm-eval-kit
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt pytest
python -m pytest -q
PYTHONPATH=src python scripts/run_demo.py
```

## Usage
```python
from llmeval.core import evaluate
evaluate()  # uses bundled samples; pass your own list of dicts to evaluate(samples)
```

## Results (measured)
Bundled 5-sample set (hand-written demo pairs):

| Metric | Value |
|---|---:|
| Mean exact-match | 0.4000 |
| Mean token-F1 | 0.5538 |
| Flagged responses | 1 / 5 (email PII in the contact sample) |

Tests: 4 passed.

## Limitations
- Lexical metrics only — no semantic similarity or model-graded judging
- Safety checks are simple regex/length heuristics, not a moderation system
- Sample set is a 5-pair demo, not a benchmark

## Roadmap
- Embedding-based semantic similarity score
- JSONL dataset loading and per-category breakdowns
- Configurable safety rule packs

## Tech stack
Python, NumPy, pytest. MIT license.

---

<p align="right"><sub>Demo project · synthetic/bundled data · metrics measured from local runs</sub></p>
