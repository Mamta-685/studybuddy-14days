
# Day 02 – Set Up and Make Your First LLM Call

**Date:** 22 December 2026

**Project:** StudyBuddy – Python for AI Engineering

## 1. Objective

The objective was to set up a Python environment, connect to a Large Language Model using an API, and generate my first response through Python.

## 2. What I implemented

- Created a virtual environment using Python's `venv`.
- Installed LangChain, LangChain-Groq and python-dotenv.
- Created a Groq account and generated an API key.
- Stored the API key in a `.env` file.
- Created `.env.example` and `.gitignore` to manage sensitive configuration.
- Integrated GPT-OSS-120B using LangChain's `ChatGroq`.
- Created a reusable `get_llm()` function in `studybuddy/llm.py`.
- Created `test_llm.py` to test the connection.
- Successfully generated my first LLM response using `llm.invoke()`.

## 3. Concepts I learned

### Virtual Environments
A virtual environment provides an isolated Python environment for managing project dependencies.

### APIs and API Keys
An API allows two software applications to communicate. An API key authenticates requests made to an external service.

### Groq
Groq provides API access to supported language models. We used it to run our selected model remotely rather than locally on our laptop.

### LangChain
LangChain is a framework that provides interfaces for working with language models and building LLM applications.

### System and Human Messages
- System message: provides instructions about how the model should behave.
- Human message: contains the user's input.

### Temperature
Temperature controls the randomness and variation in generated responses.

### How LLMs Generate Responses
- Tokenization converts text into tokens.
- Embeddings represent tokens numerically.
- Transformer architecture processes contextual relationships.
- Attention helps the model consider relationships between tokens.
- Next-token prediction generates the response sequentially.
- Inference means using a trained model to generate an output.

## 4. First Successful LLM Call

**Prompt:** What is an LLM? Explain in three short lines.

The model generated an explanation describing LLMs, their training and their applications.

This confirmed that my Python application could communicate with a remotely hosted language model.

## 5. What I understood about the architecture

The request flow was:

Python application → LangChain → Groq API → GPT-OSS-120B → Generated response.

LangChain handled the model integration, Groq provided access to the model, and the model generated the answer.

## 6. Important Learning

Today I understood the difference between training and inference.

Training involves learning patterns by adjusting model parameters. Inference involves using an already-trained model to generate responses.

Today, I performed inference, not model training.

I also learned why API keys must remain private and why environment variables are useful for managing credentials.

## 7. Next Steps

- Experiment with different system prompts.
- Compare responses at temperature 0 and 1.
- Understand how prompt instructions influence model behaviour.
