<p align="center"><img src="assets/banner.png" alt="llm-eval-kit banner" width="100%"></p>

<h1 align="center">llm-eval-kit</h1>

<p align="center"><strong>Score LLM answers. Flag the leaks.</strong></p>

<p align="center">
  <img src="https://github.com/vivekghodekar001/llm-eval-kit/actions/workflows/ci.yml/badge.svg" alt="CI">
  <img src="https://img.shields.io/badge/python-3.11-blue" alt="Python 3.11">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT">
  <a href="https://llm-eval-kit.vercel.app"><img src="https://img.shields.io/badge/live-demo-brightgreen" alt="Live demo"></a>
</p>

<p align="center">🚀 <strong>Live demo:</strong> <a href="https://llm-eval-kit.vercel.app">https://llm-eval-kit.vercel.app</a></p>

llm-eval-kit grades responses with normalized exact-match and token-F1 plus PII/length safety checks. It is benchmarked on 200 real SQuAD validation questions: two extractive baselines are scored against human-written gold answers, showing exactly how lexical metrics behave on real QA.

## Dataset

**SQuAD validation (first 200)** — Real Wikipedia reading-comprehension questions with human-written gold answers. Source: https://huggingface.co/datasets/rajpurkar/squad

## Results (measured on held-out real data)

| Metric | Value |
| --- | --- |
| First-sentence baseline token-F1 | 0.068 |
| Keyword-sentence baseline token-F1 | 0.101 |
| SQuAD questions | 200 |

## Features

- Exact-match + token-F1 scoring
- Safety checks: email, phone-like, empty, excessive length
- JSON import/export of samples and reports
- Per-sample inspector in the web tool

## Quickstart

```bash
git clone https://github.com/vivekghodekar001/llm-eval-kit.git
cd llm-eval-kit
pip install -r requirements.txt pytest
python -m pytest -q
PYTHONPATH=src python scripts/run_demo.py
```

## Limitations

Lexical metrics punish correct paraphrases; pair with semantic or model-graded judging for production evals. Safety checks are heuristics, not moderation.

---
<p align="right"><sub>Trained and tested on a real public dataset · metrics measured on held-out data</sub></p>
