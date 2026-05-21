import torch
from model1 import TextGenerator
from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("gpt2")
tokenizer.pad_token = tokenizer.eos_token
vocab_size = tokenizer.vocab_size
model = TextGenerator(vocab_size)
model.load_state_dict(torch.load("./text_gen_model.pt"))
model.eval()

def generate_text(seed_text, max_length=20):
    tokens = tokenizer.encode(seed_text, return_tensors="pt")
    with torch.no_grad():
        for _ in range(max_length):
            outputs = model(tokens)
            logits = outputs[:, -1, :]
            probs = torch.softmax(logits / 0.8, dim=-1)
            next_token = torch.multinomial(probs, 1)
            tokens = torch.cat([tokens, next_token], dim=1)
    return tokenizer.decode(tokens[0])

seed = "who is Valkyria Chronicles III"
result = generate_text(seed, max_length=100)
print(f"Seed: {seed}")
print(f"Generated: {result}")