from transformers import pipeline
pipe = pipeline("fill-mask", model="bert-base-uncased")
print(pipe("Python is a [MASK] language."))

