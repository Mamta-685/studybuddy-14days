
# Day 9 - Text Splitting and Embeddings

## 1. Text Splitting

Used RecursiveCharacterTextSplitter to divide documents into smaller chunks.

Chunk overlap: 200 characters

| Chunk Size | Total Chunks |
|---|---:|
| 300 | 937 |
| 1000 | 136 |
| 2000 | 69 |

### Observation
- Smaller chunk sizes produce more chunks.
- Larger chunk sizes produce fewer chunks.
- Chunk boundaries can sometimes cut through sentences.
- Selected chunk size: 1000 with 200 overlap.

Reason: It provides a reasonable balance between context and the number of chunks.

## 2. Embeddings

Model: sentence-transformers/all-MiniLM-L6-v2

- Total sentences: 6
- Embeddings generated: 6
- Dimensions per embedding: 384
- Pairwise cosine similarity comparisons: 15

### Sample Similarity Results

| Sentence Pair | Similarity |
|---|---:|
| I love dogs / Puppies are wonderful pets | 0.6284 |
| I love dogs / Dogs make great companions | 0.6793 |
| I love dogs / Stock market changes every day | 0.0804 |
| Puppies are wonderful pets / Cooking requires different ingredients | -0.0402 |

### Observation
Semantically related sentences generally received higher similarity scores than unrelated sentences.

## 3. StudyBuddy Integration

Created `studybuddy/kb.py` containing:

- `split_docs(docs)` - splits documents into chunks.
- `get_embeddings()` - loads the local Hugging Face embedding model.

Tested both functions successfully using `test_kb.py`.
