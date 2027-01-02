from studybuddy.kb import build_index

#build or load the existing knowledge base
store = build_index()

#check how many chunks are stored
result = store.get()

print("\nTotal chunks stored:", len(result["ids"]))
print("First stored ID:", result["ids"][0])