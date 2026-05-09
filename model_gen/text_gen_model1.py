import torch
from transformers import GPT2Tokenizer, GPT2LMHeadModel

tokenizer = GPT2Tokenizer.from_pretrained("./gpt2_tokenizer")
model = GPT2LMHeadModel.from_pretrained("./gpt2_model")

def generate_text(seed_text, max_length=50, temperature=0.7):
    input_ids = tokenizer.encode(seed_text, return_tensors="pt")
    
    output = model.generate(
        input_ids,
        max_length=max_length,
        temperature=temperature,
        top_k=50,
        top_p=0.95,
        do_sample=True,
        repetition_penalty=1.2
    )
    
    return tokenizer.decode(output[0], skip_special_tokens=True)

print(generate_text("hi can u js ?"))
# model.save_pretrained("./gpt2_model")
# tokenizer.save_pretrained("./gpt2_tokenizer")