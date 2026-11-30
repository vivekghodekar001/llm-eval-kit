from llmeval.core import evaluate_baselines

if __name__ == "__main__":
    for k, v in evaluate_baselines().items():
        print(k, v["mean_exact_match"], v["mean_token_f1"])
