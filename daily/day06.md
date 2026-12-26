# Day 6 – A Chatbot That Remembers

## Objective
Understand how LLMs maintain conversational context using chat history and how trimming affects memory.

## Concepts Learned

- **Stateless LLMs:** Every model call starts independently. The model does not automatically retain previous conversations.
- **Chat History:** Previous human and AI messages are stored and sent again with each new request.
- **System Message:** Defines the chatbot's personality, instructions and behaviour.
- **Trimming:** Removes older messages to control token usage and keep conversations within the context window.
- **Context Window:** The amount of information a model can process in a single request.

## Implementation

Created `studybuddy/chat.py` with:

- `create_history()` to initialize conversation history with StudyBuddy's system message.
- `chat(history, user_text)` to accept a user message, invoke the LLM and return the reply with updated history.
- A trimming rule that preserves the system message and the last four messages.

Created `test_chat.py` to interact with StudyBuddy through the terminal.

## Experiments and Observations

### Experiment 1: With Trimming

- Told StudyBuddy my name was Alex.
- Shared my exam date: January 10.
- Asked it about Python functions.
- Asked it to recall my name and exam date.

**Observation:** Older messages were removed. The model still had access to some previous AI responses, which sometimes repeated information from earlier messages. It eventually produced an answer that included details no longer present in the supplied history. This demonstrated that an answer alone does not prove the model actually remembers the information.

### Experiment 2: Without Trimming

Repeated the same conversation after temporarily removing the trimming rule.

**Observation:** The complete conversation history remained available, and StudyBuddy correctly recalled both my name and exam date.

## Key Learning

LLMs do not have automatic conversational memory. Applications create the experience of memory by storing and resending previous messages.

Trimming helps manage token usage, but removing older messages can cause the chatbot to lose important context. Preserving the system message ensures that the chatbot's instructions remain available.

## Files Added/Updated

- `studybuddy/chat.py`
- `test_chat.py`
- `daily/day06.md`