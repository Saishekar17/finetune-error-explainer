# Fine-tuned Error Explainer

Fine-tuned TinyLlama (1.1B) using LoRA to explain Python errors in plain English and suggest fixes.

## What it does

- Takes a Python error traceback as input
- Returns a simple explanation of what went wrong
- Suggests a concrete fix

## Example

**Input:**
TypeError: can only concatenate str (not "int") to str Code: result = "Age: " + 25
**Output:**
You are trying to join a string with a number. Python does not do that automatically. Fix: result = "Age: " + str(25)
## How it works

1. Created a dataset of 25 Python error-explanation pairs
2. Fine-tuned TinyLlama 1.1B using LoRA adapters
3. Only 0.5% of parameters are trained (LoRA keeps base model frozen)
4. Trained on free Google Colab T4 GPU in about 10 minutes

## Tech Stack

- Python
- PyTorch
- HuggingFace Transformers
- PEFT (LoRA fine-tuning)
- TRL (SFTTrainer)
- TinyLlama 1.1B as base model

## Project Structure

finetune-error-explainer/ ├── data/ │ ├── create_dataset.py │ └── error_explanations.jsonl ├── train/ │ └── finetune.py ├── inference/ │ └── predict.py ├── evaluation/ │ └── evaluate.py ├── requirements.txt └── README.md
## Setup

```bash
pip install -r requirements.txt
Create Dataset
cd data
python create_dataset.py
Train (run on Google Colab with T4 GPU)

python train/finetune.py
Training takes about 10 minutes on a free Colab T4 GPU.
Run Inference

python inference/predict.py
Evaluate

python evaluation/evaluate.py
Why LoRA?

Full fine-tuning a 1B parameter model needs expensive GPUs. LoRA only trains small adapter layers on top of the frozen base model. Same quality, fraction of the compute cost.
Results

Training loss went from 2.5 down to 0.8 over 3 epochs
Model generates relevant explanations for common Python errors
Works best on errors similar to training data
Limitations

Small dataset (25 examples) - production would need 1000+
TinyLlama is small - sometimes gives incomplete answers
This is a learning and demonstration project, not production-ready
What I learned

How LoRA reduces training cost without losing quality
How to structure training data for instruction fine-tuning
How to evaluate LLM outputs beyond just loss metrics
End-to-end ML pipeline: data creation, training, inference, evaluation
