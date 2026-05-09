from transformers import pipeline
pipe = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")
print(pipe("Long article text here...", max_length=60))