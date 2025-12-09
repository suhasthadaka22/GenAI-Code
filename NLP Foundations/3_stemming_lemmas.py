from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.corpus import wordnet
import nltk

# Download dependencies (run once)
nltk.download('wordnet')
nltk.download('omw-1.4')
nltk.download('punkt')

ps = PorterStemmer()
lemmatizer = WordNetLemmatizer()

words = ["playing", "played", "player", "running", "better", "studies", "leaves"]

print("STEMMING:")
for w in words:
    print(w, " -> ", ps.stem(w))

print("\nLEMMATIZATION:")
for w in words:
    print(w, " -> ", lemmatizer.lemmatize(w))
