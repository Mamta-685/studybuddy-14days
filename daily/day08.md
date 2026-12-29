# Day 08 – Document Loading & Summarisation

## What I learned

- **LangChain Documents:** A document contains `page_content` (actual text) and `metadata` (information about its source).
- **Document Loaders:** Used PyPDFLoader, WebBaseLoader and TextLoader to load PDF, webpage and text content.
- **Context Window:** The amount of information an LLM can process in one request.
- **Stuff Summarisation:** Combines all input text into one prompt and generates a summary.
- **Map-Reduce Summarisation:** Summarises smaller sections separately and then combines their summaries.

## Practical Implementation

Tested three types of sources:

| Source | Documents loaded |
|---|---:|
| PDF | 25 |
| Webpage | 1 |
| Text file | 1 |

Implemented `load_all()` in `studybuddy/loaders.py` to load PDF and TXT files from the data folder.

Added document summarisation to StudyBuddy using a Map-Reduce workflow and integrated a **Summarise my notes** button into the Streamlit app.

## Experiment Results

| Method | Execution time |
|---|---:|
| Stuff | 1.51 seconds |
| Map-Reduce | 255.62 seconds |

The experiments used different sources: a Wikipedia article for Stuff and a research paper for Map-Reduce. Therefore, the timings are observations from these runs, not a controlled comparison of summary completeness.

Map-Reduce was slower because it processed multiple document sections separately, but it helped handle a longer document.

## Project Outcome

StudyBuddy can now load PDF and TXT files from its data folder and generate a combined summary using Map-Reduce.

## Key Takeaway

Document loaders help bring external content into LangChain, while summarisation chains make long documents easier to understand and revise.