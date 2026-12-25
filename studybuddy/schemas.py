from pydantic import BaseModel, Field

class Flashcard(BaseModel):
    question: str = Field(
        description = " A short question about the topic"
    )

    answer: str = Field(
        description = "A clear, one-liner answer"
    )

class FlashcardSet(BaseModel):
    topic: str = Field(
        description = "The topic of the flashcard set"
    )

    cards: list[Flashcard] = Field(
        description = "Exactly five flashcards about the topic"
    )

class QuizQuestion(BaseModel):
    question: str = Field(
        description = "A multiple-choice question"
    )

    options: list[str] = Field(
        min_length=4,
        max_length=4,
        description="Exactly four answer options"
    )

    correct_index: int = Field(
        ge=0,
        le=3,
        description="Zero-based index of the correct answer"
    )

class QuizSet(BaseModel):
    topic: str = Field(
        description="The quiz topic"
    )

    questions: list[QuizQuestion] = Field(
        description="Exactly three quiz questions"
    )