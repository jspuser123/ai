import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset
import torch.optim as optim
from model1 import TextGenerator, tokenizer,vocab_size



model = TextGenerator(vocab_size, embedding_dim=128, hidden_dim=256)
model.load_state_dict(torch.load("./text_gen_model.pt"))


def generate_text(seed_text, max_length=20, temperature=0.7, top_k=50):
    """Generate text with better sampling"""
    tokens = tokenizer.encode(seed_text, return_tensors="pt")
    generated_tokens = tokens.clone()
    
    with torch.no_grad():
        for _ in range(max_length):
            outputs = model(generated_tokens)
            next_token_logits = outputs[0, -1, :] / temperature
            
            # Top-k filtering
            top_k_logits, top_k_indices = torch.topk(next_token_logits, top_k)
            next_token_logits = torch.full_like(next_token_logits, float('-inf'))
            next_token_logits[top_k_indices] = top_k_logits
            
            # Softmax and sample
            probs = torch.softmax(next_token_logits, dim=-1)
            next_token = torch.multinomial(probs, 1).unsqueeze(0)
            generated_tokens = torch.cat([generated_tokens, next_token], dim=1)
    
    generated_text = tokenizer.decode(generated_tokens[0], skip_special_tokens=True)
    return generated_text

# 8. Test generation
print("\n--- Generated Text ---")
seed = "Python is"
result = generate_text(seed, max_length=15, temperature=0.8)
print(f"Seed: {seed}")
print(f"Generated: {result}")

seed = "Machine learning"
result = generate_text(seed, max_length=15,temperature=0.8)
print(f"\nSeed: {seed}")
print(f"Generated: {result}")