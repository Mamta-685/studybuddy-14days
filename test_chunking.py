from langchain_text_splitters import RecursiveCharacterTextSplitter
from studybuddy.loaders import load_all


#Load our existing PDF and TXT docs
documents = load_all("data")

print("total documents loaded:", len(documents))

#experiment with three different chunk sizes 
chunk_sizes = [300,1000,2000]

for size in chunk_sizes:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size = size,
        chunk_overlap = 200
    )

    chunks = splitter.split_documents(documents)

    print(f"\nChunk size: {size}")
    print("Total chunks:", len(chunks))
    
    #Display the first chunk
    if chunks:
        print("First chunk preview: ")
        print(chunks[0].page_content[:2000])

print("\nChecking chunk boundaries:")

for i in range(min(3, len(chunks) - 1)):
    print(f"\nChunk {i + 1} ending:")
    print(repr(chunks[i].page_content[-100:]))

    print(f"Chunk {i + 2} starting:")
    print(repr(chunks[i + 1].page_content[:100]))