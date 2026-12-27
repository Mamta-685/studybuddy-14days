
from studybuddy.schemas import FlashcardSet, QuizSet
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

llm = get_llm()


# EXPLAIN CHAIN

explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a patient Python teacher. "
        "Explain the given topic clearly to a {level} learner "
        "in under 120 words. Focus on the actual concept, "
        "not unrelated AI engineering applications."
    ),
    (
        "human",
        "Explain {topic} with a simple Python example."
    )
])

explain_chain = explain_prompt | llm | StrOutputParser()


points_prompt = ChatPromptTemplate.from_template(
    "Turn the following explanation into exactly 3 short "
    "revision bullet points. Keep them accurate and simple:\n\n{text}"
)

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)


# FLASHCARD GENERATOR

def make_flashcards(topic):
    card_maker = llm.with_structured_output(FlashcardSet)

    prompt = (
        f"Create exactly 5 beginner-friendly flashcards about {topic}. "
        "Keep questions concise and answers accurate. "
        "Use Python and AI engineering examples where relevant."
    )

    result = card_maker.invoke(prompt)

    if len(result.cards) != 5:
        raise ValueError("Expected exactly 5 flashcards.")

    return result


# QUIZ GENERATOR

def make_quiz(topic):
    quiz_maker = llm.with_structured_output(QuizSet)

    prompt = (
        f"Create exactly 3 beginner-level multiple-choice questions about {topic}. "
        "Focus on fundamental Python concepts relevant to AI engineering. "
        "Avoid advanced frameworks and deployment topics. "
        "Each question must have exactly 4 short, distinct options. "
        "Use correct_index from 0 to 3. "
        "Ensure only one option is correct per question."
    )

    result = quiz_maker.invoke(prompt)

    if len(result.questions) != 3:
        raise ValueError("Expected exactly 3 quiz questions.")

    for question in result.questions:
        if len(question.options) != 4:
            raise ValueError("Each question must have exactly 4 options.")

        if not 0 <= question.correct_index <= 3:
            raise ValueError("Correct answer index must be between 0 and 3.")

    return result
