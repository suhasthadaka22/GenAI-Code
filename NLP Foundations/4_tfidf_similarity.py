from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

documents = [
    "AI is transforming the world",
    "Artificial intelligence is changing the world",
    "I love playing football",
]

vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform(documents)

print("Feature names:")
print(vectorizer.get_feature_names_out())

print("\nTF-IDF Vectors:")
print(vectors.toarray())

# Similarity matrix
similarity = cosine_similarity(vectors)
print("\nSimilarity Matrix:")
print(similarity)
