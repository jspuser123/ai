import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset
import torch.optim as optim
from transformers import AutoTokenizer



tokenizer = AutoTokenizer.from_pretrained("gpt2")
tokenizer.pad_token = tokenizer.eos_token

training_texts = data[0:200]  # use MUCH more data

tokenized = tokenizer(
    training_texts,
    padding=True,
    truncation=True,
    max_length=30,
    return_tensors="pt"
)

input_ids = tokenized["input_ids"]
# SHIFT TOKENS
inputs = input_ids[:, :-1]
targets = input_ids[:, 1:]
vocab_size = tokenizer.vocab_size

class TextGenerator(nn.Module):
    def __init__(self, vocab_size, embedding_dim=128, hidden_dim=256):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, embedding_dim)
        self.lstm = nn.LSTM(
            embedding_dim,
            hidden_dim,
            batch_first=True,
            num_layers=2
        )
        self.fc = nn.Linear(hidden_dim, vocab_size)

    def forward(self, x):
        x = self.embedding(x)
        x, _ = self.lstm(x)
        x = self.fc(x)
        return x

dataset = TensorDataset(inputs, targets)
loader = DataLoader(dataset, batch_size=8, shuffle=True)
model = TextGenerator(vocab_size)
optimizer = optim.Adam(model.parameters(), lr=0.001)
criterion = nn.CrossEntropyLoss()

for epoch in range(65):
    total_loss = 0
    for x, y in loader:
        optimizer.zero_grad()
        outputs = model(x)
        loss = criterion(
            outputs.reshape(-1, vocab_size),
            y.reshape(-1)
        )
        loss.backward()
        optimizer.step()
        total_loss += loss.item()

    print(f"Epoch {epoch+1} Loss {total_loss:.4f}")

torch.save(model.state_dict(), "text_gen_model.pt")