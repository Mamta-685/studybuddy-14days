
# Day 10 - Vector Stores and Retrievers

## 1. Vector Store

- Installed langchain-chroma.
- Created a persistent Chroma vector store.
- Database location: ./chroma_db
- Collection name: studybuddy.
- Total chunks indexed: 136.

Implemented build_index() to check whether the collection is empty before adding documents, preventing duplicate indexing.

## 2. Semantic Search

Tested five questions related to LLMs and assignment evaluation.

All five searches returned at least one relevant passage during manual inspection.

## 3. k Comparison

Compared k=2 and k=6.

- k=2 returned 2 chunks.
- k=6 returned 6 chunks.
- Larger k provided more passages, including a passage from the paper's Limitations section.

## 4. Similarity Search vs MMR

Question:
What are the limitations of using LLMs as assignment evaluators?

Similarity search pages:
0, 0, 0, 1

MMR pages:
0, 0, 5, 7

Observation:
MMR returned passages from more different sections of the paper, reducing repetition compared with normal similarity search.

## 5. StudyBuddy Implementation

Updated studybuddy/kb.py with:

- split_docs(docs)
- get_embeddings()
- build_index()
- get_retriever()

Successfully tested persistent storage and retrieval using Chroma.
