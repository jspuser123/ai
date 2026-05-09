import torch
from model1 import TextGenerator

# Load your model
model = TextGenerator(5000, embedding_dim=128, hidden_dim=256)
model.load_state_dict(torch.load("./text_gen_model.pt"))
model.eval()

# Test with tensor input (token IDs)
sample_input = torch.randint(0, 5000, (1, 20))  # 1 sample, 20 tokens
with torch.no_grad():
    output = model(sample_input)
print(output.shape)  # (1, 20, 5000)