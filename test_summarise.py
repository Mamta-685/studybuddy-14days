
import time

from langchain_community.document_loaders import (
    PyPDFLoader,
    WebBaseLoader,
    TextLoader
)

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm


# ----------------------------------
# 1. CREATE SUMMARISATION CHAIN
# ----------------------------------

prompt = ChatPromptTemplate.from_template(
    "Summarise the following content for a beginner "
    "in exactly 5 bullet points:\n\n{text}"
)

summarise = prompt | get_llm() | StrOutputParser()


# ----------------------------------
# 2. LOAD PDF
# ----------------------------------

pdf_docs = PyPDFLoader("data/llm_notes.pdf").load()

print("\n========== PDF ==========")
print("Total PDF documents:", len(pdf_docs))
print("First page metadata:", pdf_docs[0].metadata)


# ----------------------------------
# 3. LOAD WEB PAGE
# ----------------------------------

url = "https://en.wikipedia.org/wiki/Large_language_model"

web_docs = WebBaseLoader(url).load()

print("\n========== WEB PAGE ==========")
print("Total web documents:", len(web_docs))
print("Web metadata:", web_docs[0].metadata)


# ----------------------------------
# 4. LOAD TEXT FILE
# ----------------------------------

text_docs = TextLoader(
    "data/notes.txt",
    encoding="utf-8"
).load()

print("\n========== TEXT FILE ==========")
print("Total text documents:", len(text_docs))
print("Text metadata:", text_docs[0].metadata)


# ----------------------------------
# 5. STUFF SUMMARISATION
# ----------------------------------

print("\n========== STUFF SUMMARY ==========")

web_text = web_docs[0].page_content[:8000]

start = time.perf_counter()

web_summary = summarise.invoke({
    "text": web_text
})

stuff_time = time.perf_counter() - start

print("\nWeb page summary:")
print(web_summary)

print("\nStuff execution time:", round(stuff_time, 2), "seconds")


# ----------------------------------
# 6. MAP-REDUCE SUMMARISATION
# ----------------------------------

print("\n========== MAP-REDUCE SUMMARY ==========")

start = time.perf_counter()

# MAP: Summarise every PDF page separately

page_summaries = summarise.batch(
    [
        {"text": page.page_content}
        for page in pdf_docs
    ],
    config={"max_concurrency": 1}
)

print("Individual page summaries:", len(page_summaries))

# REDUCE: Combine all page summaries

combined_summaries = "\n\n".join(page_summaries)

final_summary = summarise.invoke({
    "text": combined_summaries
})

map_reduce_time = time.perf_counter() - start

print("\nFinal PDF summary:")
print(final_summary)

print(
    "\nMap-reduce execution time:",
    round(map_reduce_time, 2),
    "seconds"
)


# ----------------------------------
# 7. COMPARE EXECUTION TIMES
# ----------------------------------

print("\n========== TIME COMPARISON ==========")

print("Stuff:", round(stuff_time, 2), "seconds")
print("Map-reduce:", round(map_reduce_time, 2), "seconds")

if stuff_time < map_reduce_time:
    print("Stuff was faster.")
elif map_reduce_time < stuff_time:
    print("Map-reduce was faster.")
else:
    print("Both took approximately the same time.")
