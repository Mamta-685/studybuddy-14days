
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet


llm = get_llm()


# EXPLANATION CHAIN

explain_prompt = ChatPromptTemplate.from_template(
    """
    You are a patient Python teacher.
    Explain the following topic to a {level} learner.

    Topic: {topic}

    Explain it in simple language.
    Use a practical example wherever helpful.
    Avoid unnecessary technical jargon.
    """
)

explain_chain = explain_prompt | llm | StrOutputParser()


# STUDY CHAIN

points_prompt = ChatPromptTemplate.from_template(
    """
    Explain the topic "{topic}" to a beginner.

    Include:
    1. A clear explanation.
    2. A simple example.
    3. Three important revision points.

    Use beginner-friendly language.
    """
)

study_chain = points_prompt | llm | StrOutputParser()


# FLASHCARD GENERATION

def make_flashcards(topic):
    structured_llm = llm.with_structured_output(FlashcardSet)

    prompt = f"""
    Create exactly 5 useful flashcards about {topic}.

    Each flashcard must contain:
    - A clear question
    - A simple and accurate answer

    Make them suitable for beginners.
    """

    return structured_llm.invoke(prompt)


# QUIZ GENERATION

def make_quiz(topic):
    structured_llm = llm.with_structured_output(QuizSet)

    prompt = f"""
    Create exactly 3 multiple-choice questions about {topic}.

    Each question must have:
    - Four answer options
    - One correct answer
    - The correct answer index
    - A short explanation

    Make the questions suitable for beginners.
    """

    return structured_llm.invoke(prompt)


# DOCUMENT SUMMARISATION

summarise_prompt = ChatPromptTemplate.from_template(
    """
    You are a helpful study assistant.

    Summarise the following document content for a beginner.
    Give exactly 5 informative bullet points.
    Preserve important facts and key ideas.

    Content:
    {text}
    """
)

summarise_chain = (
    summarise_prompt
    | llm
    | StrOutputParser()
)


def summarise_documents(documents):

    # MAP: Summarise each document separately

    page_summaries = summarise_chain.batch(
        [
            {"text": document.page_content}
            for document in documents
            if document.page_content.strip()
        ],
        config={"max_concurrency": 1}
    )

    # REDUCE: Combine individual summaries

    combined_summaries = "\n\n".join(page_summaries)

    final_summary = summarise_chain.invoke({
        "text": combined_summaries
    })

    return final_summary
