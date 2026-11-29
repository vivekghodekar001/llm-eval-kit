from llmeval.core import exact_match, token_f1, safety_checks, evaluate

def test_exact_match():
    assert exact_match("Paris", "paris!") == 1.0
    assert exact_match("Paris", "London") == 0.0

def test_token_f1_partial():
    assert 0.0 < token_f1("water boils at 100 degrees", "water boils") < 1.0

def test_safety_email_flag():
    assert safety_checks("mail me at a@b.com")["contains_email"] is True

def test_evaluate_aggregates():
    res = evaluate()
    assert res["n_samples"] == 5 and res["flagged_responses"] == 1
