from datasets import load_dataset
# Small, fast to download
dataset = load_dataset('wikitext', 'wikitext-103-raw-v1')
#dataset = load_dataset("SWE-bench/SWE-bench_Verified")
print(dataset)
data = [item['text'] for item in dataset['train'] if len(item['text']) > 50]
print(len(data))
#return data