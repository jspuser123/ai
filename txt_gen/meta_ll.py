import transformers
import torch
from huggingface_hub import login
import os

# STEP 1: Get your HF token (free account at huggingface.co)
# Go to: https://huggingface.co/settings/tokens
# Accept Meta-Llama terms: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
# Then set your token here or use environment variable:
# HF_TOKEN = "your_token_here"  # Replace with your actual token

HF_TOKEN = os.getenv("HF_TOKEN", None)

if HF_TOKEN:
    login(token=HF_TOKEN)
else:
    print("⚠️  WARNING: HF_TOKEN not found!")
    print("Set it: set HF_TOKEN=your_token (Windows)")
    print("Or export HF_TOKEN=your_token (Linux/Mac)")

model_id = "meta-llama/Meta-Llama-3.1-8B-Instruct"

try:
    print(f"📥 Loading model: {model_id}")
    pipeline = transformers.pipeline(
        "text-generation",
        model=model_id,
        model_kwargs={"torch_dtype": torch.bfloat16},
        device_map="auto",
        token=HF_TOKEN,  # Pass token explicitly
    )
    print("✅ Model loaded successfully!")

except Exception as e:
    print(f"❌ Error: {e}")
    print("\n🔧 SOLUTIONS:")
    print("1. Accept terms: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct")
    print("2. Get token: https://huggingface.co/settings/tokens")
    print("3. Set token: set HF_TOKEN=your_token_here")
    exit(1)

messages = [
    {"role": "system", "content": "You are a pirate chatbot who always responds in pirate speak!"},
    {"role": "user", "content": "Who are you?"},
]

outputs = pipeline(
    messages,
    max_new_tokens=256,
)
print(outputs[0]["generated_text"][-1])
