# Fine-tuned Error Explainer

Fine-tuned TinyLlama (1.1B) using LoRA to explain Python errors in plain English and suggest fixes.

## What it does
- Input: Python error traceback
- Output: Simple explanation + concrete fix

## How it works
1. Created dataset of 25 Python error-explanation pairs
2. Fine-tuned TinyLlama using LoRA (only 0.5% of parameters trained)
3. Model learns to match error patterns to human-readable explanations

## Tech Stack
- PyTorch
- HuggingFace Transformers
- PEFT (LoRA)
- TRL (SFTTrainer)
- TinyLlama 1.1B base model

## Why LoRA?
Full fine-tuning needs expensive GPUs. LoRA trains small adapter layers on top of a frozen base model. Result: same quality, fraction of the compute. Trained on free Google Colab T4 GPU in ~10 minutes.

## Setup

```bash
pip install -r requirements.txt