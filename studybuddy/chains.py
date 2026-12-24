
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

llm = get_llm()

# Create a reusable prompt template
explain_prompt = ChatPromptTemplate.from_messages([
    # ("system", "You explain topics to a {level} learner in under 120 words."),
    ("system", "You are an AI engineering teacher. Explain topics to a {level} learner in under 120 words."),
    # ("human", "Explain {topic}.")
    ("human", "Explain {topic} in the context of Artificial Intelligence and Large Language Models (LLMs).")
])

# Connect prompt, model and parser
explain_chain = explain_prompt | llm | StrOutputParser()


# Prompt for generating revision points
points_prompt = ChatPromptTemplate.from_template(
    "Turn the following explanation into exactly 3 short "
    "revision bullet points. Keep them accurate and simple:\n\n{text}"
)

# Connect both steps into one workflow
study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)


# Run the chain
result = explain_chain.invoke({
    "level": "college",
    "topic": "embeddings"
})

print(result)
