from transformers import pipeline

step1 = pipeline("summarization",  model="facebook/bart-large-cnn")
step2 = pipeline("translation_en_to_fr", model="Helsinki-NLP/opus-mt-en-fr")
step3 = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")

text = "Your long article here..."

# Each output forwards to the next ↓
summary   = step1(text)[0]["summary_text"]
french    = step2(summary)[0]["translation_text"]
sentiment = step3(french[:512])[0]

print(sentiment)  # {'label': 'POSITIVE', 'score': 0.97}