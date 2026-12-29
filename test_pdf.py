
from langchain_community.document_loaders import PyPDFLoader

# Load the PDF
loader = PyPDFLoader("data/llm_notes.pdf")
documents = loader.load() #.load() reads the PDF and returns a list of LangChain Document objects.

# Display the number of documents
print("Total documents:", len(documents)) #len(documents) tells you how many pages were extracted as documents.

# Inspect the first document
print("\nFirst page content:")
print(documents[0].page_content[:1000])

# Inspect its metadata
print("\nFirst page metadata:")
print(documents[0].metadata)
