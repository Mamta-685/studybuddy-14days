from studybuddy.kb import get_retriever

questions = [
    "How are large language models trained?",
    "What is the role of human evaluation in assessing LLMs?",
    "What challenges do teachers face when evaluating assignments?",
    "How can AI provide feedback to students?",
    "What are the limitations of using LLMs as assignment evaluators?"
]

retriever = get_retriever(k=4)

for question in questions:
    print("\n" + "=" * 70)
    print("QUESTION:", question)
    print("=" * 70)

    results = retriever.invoke(question)

    for i, doc in enumerate(results, 1):
        print(f"\nResult {i}")
        print("Source:", doc.metadata.get("source"))
        print("Page:", doc.metadata.get("page"))
        print("Content:", doc.page_content[:300])