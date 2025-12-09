from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")

sample = "I Love Programming in Python!"
tokens = tokenizer.tokenize(sample)

print(tokens)
print(tokenizer.convert_tokens_to_ids(tokens))