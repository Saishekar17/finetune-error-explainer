import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel


def load_model(base_model_name, adapter_path):
    tokenizer = AutoTokenizer.from_pretrained(base_model_name)
    tokenizer.pad_token = tokenizer.eos_token

    base_model = AutoModelForCausalLM.from_pretrained(
        base_model_name,
        torch_dtype=torch.float16,
        device_map="auto",
    )

    model = PeftModel.from_pretrained(base_model, adapter_path)
    model.eval()

    return model, tokenizer


def predict(model, tokenizer, error_text):
    prompt = f"""### Instruction:
Explain this Python error and suggest a fix.

### Input:
{error_text}

### Response:
"""

    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)

    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=200,
            temperature=0.7,
            top_p=0.9,
            do_sample=True,
        )

    response = tokenizer.decode(outputs[0], skip_special_tokens=True)
    response = response.split("### Response:")[-1].strip()
    return response


if __name__ == "__main__":
    base_model = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"
    adapter_path = "./final_model"

    print("Loading model...")
    model, tokenizer = load_model(base_model, adapter_path)

    test_error = """TypeError: can only concatenate str (not "int") to str

Code: message = "Count: " + 42"""

    print(f"\nError:\n{test_error}")
    print(f"\nExplanation:\n{predict(model, tokenizer, test_error)}")