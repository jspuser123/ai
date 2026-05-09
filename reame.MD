pip install transformers torch

# 1. basic model load
```python
from transformers import AutoModel, AutoTokenizer

model_name = "bert-base-uncased"  # or any HF model ID

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModel.from_pretrained(model_name)
```

# 2. comman task
```python
from transformers import pipeline

# Text classification
classifier = pipeline("text-classification", model="distilbert-base-uncased-finetuned-sst-2-english")
result = classifier("I love this product!")
print(result)  # [{'label': 'POSITIVE', 'score': 0.99}]

# Text generation
generator = pipeline("text-generation", model="gpt2")
result = generator("Once upon a time", max_length=50)
print(result[0]["generated_text"])

# Question answering
qa = pipeline("question-answering", model="deepset/roberta-base-squad2")
result = qa(question="What is AI?", context="AI is artificial intelligence.")
print(result)

# Translation
translator = pipeline("translation_en_to_fr", model="Helsinki-NLP/opus-mt-en-fr")
print(translator("Hello, how are you?"))

# Summarization
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
print(summarizer("Long text here...", max_length=100))
```

# 4. Manual Tokenize + Inference 
```python
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

model_name = "distilbert-base-uncased-finetuned-sst-2-english"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(model_name)

text = "This is amazing!"
inputs = tokenizer(text, return_tensors="pt")  # "pt" = PyTorch

with torch.no_grad():
    outputs = model(**inputs)

logits = outputs.logits
predicted_class = logits.argmax(dim=-1).item()
print(model.config.id2label[predicted_class])  # POSITIVE
```

# 5. save model
```python
# Save
model.save_pretrained("./my_model")
tokenizer.save_pretrained("./my_model")

# Load from local path
model = AutoModel.from_pretrained("./my_model")
tokenizer = AutoTokenizer.from_pretrained("./my_model")
```

# this is ai include details
```bash
pip install transformers torch
# 1. basic model load
# 2. comman task and tokenizer + model train
# 3. manual tokenizer + inference
# 4. data set prepare
# 5. save model
```