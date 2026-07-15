import json
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from inference.predict import load_model, predict


def evaluate(model, tokenizer, test_file):
    with open(test_file, "r") as f:
        examples = [json.loads(line) for line in f]

    correct = 0
    total = len(examples)

    for i, example in enumerate(examples):
        prediction = predict(model, tokenizer, example["input"])

        expected_words = set(example["output"].lower().split())
        pred_words = set(prediction.lower().split())

        overlap = len(expected_words & pred_words)
        score = overlap / len(expected_words) if expected_words else 0

        status = "PASS" if score > 0.3 else "FAIL"
        if score > 0.3:
            correct += 1

        print(f"[{i+1}/{total}] Score: {score:.2f} {status}")

    accuracy = correct / total * 100
    print(f"\nResult: {correct}/{total} passed ({accuracy:.1f}%)")


if __name__ == "__main__":
    base_model = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"
    adapter_path = "./final_model"

    print("Loading model...")
    model, tokenizer = load_model(base_model, adapter_path)

    print("Evaluating...\n")
    evaluate(model, tokenizer, "./data/error_explanations.jsonl")