### Tokenization
## 📌 What is Tokenization?

Breaking text into smaller meaningful units (tokens).

Example:

Input: "I love programming in Python!"
Tokens: ["I", "love", "programming", "in", "Python"]

### 📌 What is Stemming?

Reduces a word to its root by chopping off suffixes (often aggressively, not necessarily valid language root).

Example:

"playing", "played", "player"  →  "play"

### 📌 What is Lemmatization?

Reduces a word to its actual dictionary base form while considering context.

## Example:

"better" → "better"
"running" → "run"

Lemmatization did not convert “better → good” because we didn’t provide POS (Part of Speech) context, so WordNet treated it as a general noun/adjective.
With proper POS tagging, it would convert.
"better" → "good"


## Feature        || Stemming                 ||	Lemmatization
   Output	      || May not be a real word   ||Always valid language word
   Context aware  || ❌ No	                 ||✅ Yes
   Methods	      || Rule-based cutting	      ||WordNet + POS tagging


### Text Vectorization & Embeddings

## 🧠 Why do we need embeddings?

Because ML/LLMs cannot understand raw text — they understand numbers representing meaning.