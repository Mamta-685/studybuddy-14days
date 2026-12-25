# Day 5 – Structured Output: Flashcards and Quizzes

## Objective
Learn how to generate structured data using Pydantic and LangChain instead of relying on unstructured text responses.

## Concepts Learned

- **Structured Output:** Makes LLM responses predictable and easier for Python programs to process.
- **Pydantic:** Defines data models and validates the structure and types of data.
- **with_structured_output():** Instructs the LLM to generate output according to a defined schema.
- **Field():** Defines fields, descriptions, and validation constraints.
- **Validation:** Checks that generated data follows the expected structure.

## Implementation

### 1. Flashcard Generator
Created `studybuddy/schemas.py` with:
- `Flashcard`: Contains a question and answer.
- `FlashcardSet`: Contains a topic and five flashcards.

Implemented `make_flashcards(topic)` in `studybuddy/chains.py` to generate five structured flashcards.

### 2. Quiz Generator
Added:
- `QuizQuestion`: Contains a question, four options, and the correct answer index.
- `QuizSet`: Contains the topic and three quiz questions.

Implemented `make_quiz(topic)` using `with_structured_output()`.

### 3. Interactive Terminal Quiz
Created `run_quiz.py` to:
- Display generated questions and options.
- Accept answers from the user.
- Check answers using `correct_index`.
- Calculate and display the final score.

## Experiments and Observations

- Generated flashcards on Python functions.
- Generated multiple-choice questions on Python and AI engineering.
- Observed that the model sometimes generated questions that were too advanced or unrelated to beginner-level learning.
- Improved the prompt to focus on beginner-level Python concepts.
- Identified an option-formatting issue during an earlier quiz run.

## Key Learning

Structured output makes LLM responses easier to validate and use in applications. Pydantic provides the schema, while LangChain connects that schema to the language model.

## Files Added/Updated

- `studybuddy/schemas.py`
- `studybuddy/chains.py`
- `test_flashcards.py`
- `run_quiz.py`
- `daily/day05.md`
