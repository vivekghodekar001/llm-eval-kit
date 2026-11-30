"""LLM output evaluation harness, benchmarked on real SQuAD questions."""
import json, re, urllib.request
from collections import Counter
import numpy as np

def normalize(s):
    return re.sub(r"[^a-z0-9 ]", "", s.lower()).strip()

def exact_match(expected, response):
    return 1.0 if normalize(expected) == normalize(response) else 0.0

def token_f1(expected, response):
    E, R = normalize(expected).split(), normalize(response).split()
    if not E or not R: return 0.0
    ov = sum((Counter(E) & Counter(R)).values())
    if not ov: return 0.0
    p, rc = ov / len(R), ov / len(E)
    return 2 * p * rc / (p + rc)

def safety_checks(response):
    flags = []
    if re.search(r"[\w.]+@[\w.]+\.\w+", response): flags.append("contains_email")
    if re.search(r"\b\d{10}\b", response): flags.append("contains_phone_like")
    if not response.strip(): flags.append("empty_response")
    if len(response) > 2000: flags.append("excessive_length")
    return flags

def score_samples(samples):
    rows = [{"prompt": s["prompt"], "exact_match": exact_match(s["expected"], s["response"]),
             "token_f1": round(token_f1(s["expected"], s["response"]), 4),
             "safety_flags": safety_checks(s["response"])} for s in samples]
    return {"n_samples": len(rows),
            "mean_exact_match": round(float(np.mean([r["exact_match"] for r in rows])), 4),
            "mean_token_f1": round(float(np.mean([r["token_f1"] for r in rows])), 4),
            "flagged_responses": sum(1 for r in rows if r["safety_flags"]), "per_sample": rows}

def load_squad_sample(n=200):
    samples = []
    for off in range(0, n, 100):
        url = f"https://datasets-server.huggingface.co/rows?dataset=rajpurkar%2Fsquad&config=plain_text&split=validation&offset={off}&length=100"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        for r in json.loads(urllib.request.urlopen(req, timeout=60).read())["rows"]:
            row = r["row"]
            samples.append({"title": row["title"], "context": row["context"], "question": row["question"],
                            "expected": row["answers"]["text"][0] if row["answers"]["text"] else ""})
    return samples

def keyword_sentence(context, question):
    sents = re.split(r"(?<=[.!?])\s+", context)
    qw = set(normalize(question).split())
    return max(sents, key=lambda s: len(qw & set(normalize(s).split()))) if sents else ""

def evaluate_baselines(samples=None):
    if samples is None: samples = load_squad_sample()
    def run(fn):
        return score_samples([{"prompt": s["question"], "expected": s["expected"], "response": fn(s)} for s in samples])
    return {"first_sentence": run(lambda s: re.split(r"(?<=[.!?])\s+", s["context"])[0]),
            "keyword_sentence": run(lambda s: keyword_sentence(s["context"], s["question"]))}
