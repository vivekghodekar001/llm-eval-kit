from llmeval.core import exact_match, token_f1, safety_checks, score_samples

def test_exact_match_normalizes():
    assert exact_match("Paris", "paris!") == 1.0
    assert exact_match("Paris", "London") == 0.0

def test_token_f1_partial():
    assert 0 < token_f1("water boils at 100 degrees", "Water boils at 100 degrees at sea level") < 1

def test_safety_flags_email():
    assert "contains_email" in safety_checks("mail me at a@example.com")
    assert safety_checks("Paris") == []

def test_score_samples_aggregates():
    rep = score_samples([{"prompt": "q", "expected": "4", "response": "4"},
                         {"prompt": "q2", "expected": "red", "response": "blue"}])
    assert rep["mean_exact_match"] == 0.5 and rep["n_samples"] == 2
