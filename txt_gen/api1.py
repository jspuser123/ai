from huggingface_hub import InferenceClient

client = InferenceClient(
    model="openai-community/gpt2",
    token="hf_your_token"
)

result = client.text_generation(
    "Hello world",
    max_new_tokens=50
)

print(result)