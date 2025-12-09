import re

def custom_tokenizer(text):
    # convert to lowercase
    text = text.lower()
    # remove punctuation
    text = re.sub(r'[^\w\s]', '', text)
    # split text into tokens using whitespace
    tokens = text.split()
    return tokens

if __name__ == "__main__":
    sample = "I Love Programming in Python!!!"
    print(custom_tokenizer(sample))
