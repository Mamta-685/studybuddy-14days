import numpy as np
from langchain_huggingface import HuggingFaceEmbeddings

#load a local Hugging face embedding model

emb = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

#six sentences: three related and three unrelated

sentences = [
    "I love dogs.",
    "Puppies are wonderful pets.",
    "Dogs make great companions.",
    "The stock market changes every day.",
    "Cooking requires different ingredients.",
    "The Earth revolves around the Sun."
]


# Convert sentences into numerical vectors

vectors = emb.embed_documents(sentences)

print("Total embeddings:", len(vectors))
print("Numbers in first embedding:", len(vectors[0]))

# Cosine similarity function
def cosine(x,y):
    return np.dot(x,y) / (
        np.linalg.norm(x) * np.linalg.norm(y)
    )


#compare every unique pair

print("\nCosine Similarity Scores:\n")

for i in range(len(sentences)):
    for j in range(i + 1, len(sentences)):

        score = cosine(vectors[i], vectors[j])

        print(f"{sentences[i]} <-> {sentences[j]}")
        print(f"Similarity: {score:.4f}\n")