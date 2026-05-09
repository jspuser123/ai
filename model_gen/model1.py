import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset
import torch.optim as optim
from transformers import AutoTokenizer
import numpy as np


# 1. Load a real tokenizer and prepare data
tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")

# Sample training text (use your own dataset)
training_texts = [
    "Python is a programming language for data science",
    "Machine learning models can predict future trends",
    "Natural language processing helps computers understand text",
    "Deep learning uses neural networks with many layers",
    "Transformers are powerful models for NLP tasks",
    "BERT is trained on a large corpus of text",
    "Text generation creates new sentences from patterns",
    "Neural networks learn from data through backpropagation",
    "Gradient descent optimizes model weights efficiently",
    "Python enables rapid development of AI applications",
    "Data preprocessing is crucial for machine learning",
    "Feature engineering improves model performance significantly",
    "Tokenization converts text into computational tokens",
    "Word embeddings capture semantic relationships between words",
    "Attention mechanisms allow models to focus on relevant information",
    "Transfer learning reuses pretrained models for new tasks"
] * 3 

# 2. Tokenize the data
tokenized_data = tokenizer(training_texts, padding=True, truncation=True, 
                           return_tensors="pt", max_length=30)
input_ids = tokenized_data['input_ids']
vocab_size = tokenizer.vocab_size

print(f"Vocab size: {vocab_size}")
print(f"Input shape: {input_ids.shape}")




class TextGenerator(nn.Module):
    def __init__(self, vocab_size, embedding_dim=128, hidden_dim=256):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, embedding_dim)
        self.lstm = nn.LSTM(embedding_dim, hidden_dim, batch_first=True, num_layers=2)
        self.fc = nn.Linear(hidden_dim, vocab_size)
        self.dropout = nn.Dropout(0.2)
    
    def forward(self, x):
        embedded = self.dropout(self.embedding(x))
        lstm_out, _ = self.lstm(embedded)
        output = self.fc(lstm_out)
        return output

# texts = torch.randint(0, 5000, (100, 20))  # 100 samples, 20 tokens each
# targets = texts.clone() # Ensure targets have the same shape and value range as token IDs

dataset = TensorDataset(input_ids, input_ids)
loader = DataLoader(dataset, batch_size=2, shuffle=True)

model = TextGenerator(vocab_size, embedding_dim=128, hidden_dim=256)
optimizer = optim.Adam(model.parameters(), lr=0.001)
criterion = nn.CrossEntropyLoss()
print("\nTraining...")
for epoch in range(100):
    total_loss = 0
    for batch_input, batch_target in loader:
        optimizer.zero_grad()
        outputs = model(batch_input)
        loss = criterion(outputs.view(-1, vocab_size), batch_target.view(-1))
        loss.backward()
        optimizer.step()
        total_loss += loss.item()
    
    if (epoch + 1) % 5 == 0:
        print(f"Epoch {epoch+1}, Loss: {total_loss:.4f}")
# 6. Save the model
torch.save(model.state_dict(), "./text_gen_model.pt")
print("\nModel saved to ./text_gen_model.pt")


# Save the model checkpoint
# checkpoint = {
#     'model': pipe.model.state_dict(),
#     'tokenizer': pipe.tokenizer,
#     'config': pipe.model.config
# }
# torch.save(checkpoint, "./bert_full_checkpoint.pt")
model.eval()