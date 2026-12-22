from studybuddy.llm import get_llm

question  = "explain what an llm is to a six year old kid."

prompts = [
    "you are a funny teacher for kids. ",
    "you are a patient teacher for kids. ",
    "you are a strict examiner. give precise explanation.",
    "you are a friendly teacher who explains using bedtime stories."
]

print("four personality experiments")

for prompt in prompts:
    llm = get_llm(temperature=0.3)

    response = llm.invoke([
        ("system", prompt),
        ("human", question)
    ])

    print("\nSYSTEM:", prompt)
    print("RESPONSE:", response.content)

print("\nTEMPERATURE EXPERIMENT")

for temp in [0,1]:
    llm = get_llm(temperature=temp)

    response = llm.invoke([
        ("system", "you are a creative python teacher."),
        ("human", "explain python in three sentences.")
    ])

    print(f"\nTEMPERATURE: {temp}")
    print(response.content)