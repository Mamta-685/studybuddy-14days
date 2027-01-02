from studybuddy.kb import get_retriever

question = "what are the limitations of using LLMs as assignment evaluators?"

#normal similarity search 
similarity_retriever = get_retriever(
    k=4,
    search_type="similarity"
)

#MMR search
mmr_retriever = get_retriever(
    k=4,
    search_type="mmr"
)

print("\n========== SIMILARITY SEARCH ==========")

similarity_results = similarity_retriever.invoke(question)

for i, doc in enumerate(similarity_results, 1):
    print(f"\nResult {i}")
    print("Page:", doc.metadata.get("page"))
    print("Content:", doc.page_content[:250])

print("\n========== MMR SEARCH ==========")

mmr_results = mmr_retriever.invoke(question)

for i, doc in enumerate(mmr_results, 1):
    print(f"\nResult {i}")
    print("Page:", doc.metadata.get("page"))
    print("Content:", doc.page_content[:250])