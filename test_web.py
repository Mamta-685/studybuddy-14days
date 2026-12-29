from langchain_community.document_loaders import WebBaseLoader

url = "https://en.wikipedia.org/wiki/Large_language_model"

loader = WebBaseLoader(url)
documents = loader.load()

print("total documents: ", len(documents))

print("\nFirst document content: ")
print(documents[0].page_content[:1000])

print("\nMetadata:")
print(documents[0].metadata)