# Day 3 – Open and Closed Models: Groq, Ollama and LangChain Ecosystem

## Objective
Understand the difference between open-weight and closed models, compare LLM performance, and learn how to switch model providers through configuration.

## 1. Open-weight vs Closed Models

- **Open-weight models:** Their trained weights are available for download and use under their respective licences. Examples: Llama, Gemma and Mistral.
- **Closed models:** Their model weights are not publicly available. Examples: GPT, Gemini and Claude.

Open-weight does not necessarily mean completely open-source.

## 2. Groq vs Ollama

| Feature | Groq | Ollama |
|---|---|---|
| Execution | Cloud | Local |
| Internet | Required | Not required after setup and model download |
| Hardware | Remote infrastructure | Uses local hardware |
| Privacy | Prompts sent to cloud | Data can remain on local machine |
| Cost | Depends on API plan and limits | Software is free; local hardware has a cost |

## 3. Model Comparison

I compared two Groq models using the same three prompts.

| Model | Average response time |
|---|---:|
| GPT-OSS 120B | 2.21 seconds |
| GPT-OSS 20B | 1.43 seconds |

The smaller model was faster in my test. The larger model generally provided more detailed explanations.

Quality scores were based on accuracy, clarity and following instructions.

## 4. LangChain Ecosystem

- `langchain-core`: Core interfaces, messages and prompt abstractions.
- `langchain`: Higher-level components for building LLM applications.
- `langchain-groq`: Groq integration.
- `langchain-ollama`: Ollama integration.
- `LangGraph`: Stateful workflows and agents.
- `LangSmith`: Tracing, debugging and evaluation.

## 5. Implementation

Updated `studybuddy/llm.py` to read `LLM_PROVIDER` from `.env`.

The `get_llm()` function now supports:
- Groq
- Ollama

The rest of the application can continue using `get_llm()` without needing to know which provider is selected.

## 6. Key Learnings

1. Larger models are not automatically faster.
2. Smaller models can be useful for simpler tasks.
3. Cloud and local inference have different hardware, privacy and connectivity trade-offs.
4. Configuration-based provider switching makes applications more flexible.
5. LangChain provides a common interface for working with different model providers.

## 7. Hardware Decision

I used cloud-based model comparison instead of running Ollama locally because my laptop has limited RAM.

This kept the experiment practical while allowing me to compare two models.

## Conclusion

Day 3 helped me understand model selection, inference options and provider abstraction. I also made StudyBuddy more flexible by introducing configurable LLM providers.