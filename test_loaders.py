from studybuddy.loaders import load_all

documents = load_all("data")

print("Total documents loaded:", len(documents))

for index, document in enumerate(documents, start=1):
    print(f"\nDocument {index}")
    print("Source:", document.metadata["source"])
    print("Content preview:", document.page_content[:150])