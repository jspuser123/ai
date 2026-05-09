from transformers import pipeline
import warnings
import os
import logging
import transformers

# Suppress ALL warnings and logs
warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)
# Suppress transformers logs
transformers.logging.set_verbosity_error()
# Suppress TensorFlow logs
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
os.environ["TRANSFORMERS_NO_ADVISORY_WARNINGS"] = "1"
os.environ["PYTORCH_CUDA_ALLOC_CONF"] = "expandable_segments:True"
# Suppress torch warnings
import torch
torch.set_printoptions(precision=2)


pipe = pipeline("text-generation", model="gpt2")

question = "do you write python simple code?"
response = pipe(question, max_new_tokens=50)
print(response[0]["generated_text"])