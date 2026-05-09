from transformers import pipeline


model_id = "gpt2"  # ⚡ Download: 500MB, Runs instantly

pipeline = pipeline(
    "text-generation",
    model=model_id,
    device_map="auto",
)

outputs = pipeline("Who are you?", max_new_tokens=50)
print(outputs[0]["generated_text"])