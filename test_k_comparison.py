from studybuddy.kb import get_retriever

question = "what are the limitations of using LLMs as assignment evaluators?"

for k in [2,6]:
    print("\n" + "=" * 60)
    print(f"RESULTS WITH k={k}")
    print("=" * 60)

    retriever = get_retriever(k=k)
    results = retriever.invoke(question)

    for i, doc in enumerate(results, 1):
        print(f"\nResult {i}")
        print("Source:", doc.metadata.get("source"))
        print("Page:", doc.metadata.get("page"))
        print("Content:", doc.page_content[:250])