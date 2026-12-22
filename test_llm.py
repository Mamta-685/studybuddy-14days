from studybuddy.llm import get_llm

llm = get_llm()

response = llm.invoke([
    ("system", "You are a patient Python Teacher."),
    ("human", "What is an LLM? explain in three short lines.")
])

print(response.content)