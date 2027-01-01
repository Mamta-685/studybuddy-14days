from studybuddy.loaders import load_all
from studybuddy.kb import split_docs, get_embeddings

#Test 1: Document splitting
docs = load_all("data")
chunks = split_docs(docs)

print("original documents:", len(docs))
print("total chunks:", len(chunks))
print("first chunk preview:")
print(chunks[0].page_content[:200])


#test 2: Embedding model
embeddings = get_embeddings()

vector = embeddings.embed_query("i love learning ai")

print("\nEmbedding dimensions:", len(vector))