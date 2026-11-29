import json, sys
sys.path.insert(0, "src")
from llmeval.core import evaluate
print(json.dumps({"llm_eval_report": evaluate()}, indent=2))
