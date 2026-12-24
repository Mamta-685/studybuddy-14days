# Day 4 – Prompt Templates and Your First Chain

## Objective
Learn how to create reusable prompt templates, connect LLM components using LCEL, and build a multi-step AI workflow.

## 1. Concepts Learned

- **Prompt Templates:** Reusable prompts containing variables such as `{topic}` and `{level}`.
- **LCEL:** LangChain Expression Language, which connects components using the pipe operator (`|`).
- **Output Parser:** `StrOutputParser()` converts AI message responses into plain text.
- **Workflows vs Agents:** A workflow follows predefined steps, whereas an agent can decide which steps or tools to use.
- **Batch Processing:** `.batch()` runs a chain on multiple inputs.

## 2. Implementation

Created `studybuddy/chains.py` containing two chains.

### Explain Chain

The first chain accepts a topic and learning level, generates an explanation, and returns plain text.

```python
explain_chain = explain_prompt | llm | StrOutputParser()
```

### Study Chain

The second chain takes the explanation from the first chain and converts it into exactly three revision points.

```python
study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)
```

## 3. Batch Processing

Tested the workflow on three AI engineering topics:

- Tokens
- Temperature
- Context Window

Used `.batch()` to process all three topics through the same workflow.

## 4. Prompt Improvement

Initially, the model interpreted temperature as physical temperature.

I improved the system prompt by specifying that explanations should be in the context of Artificial Intelligence and Large Language Models.

This helped produce relevant explanations.

## 5. Key Learnings

1. Prompt templates make prompts reusable.
2. LCEL connects multiple components into a single chain.
3. Output parsers simplify model responses.
4. One chain's output can become another chain's input.
5. Batch processing allows multiple inputs to be handled through the same workflow.
6. Clear context in prompts improves response relevance.

## 6. Workflow vs Agent

A workflow follows steps predefined by the developer, whereas an agent can decide which actions or tools to use based on the task.

## Conclusion

Today I built my first multi-step AI workflow for StudyBuddy. It explains a topic and automatically generates three revision points, making the learning process more structured.