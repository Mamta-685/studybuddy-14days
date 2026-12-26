from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

llm = get_llm()

SYSTEM_PROMPT = """ You are StudyBuddy, a friendly study helper for beginners.
Explain concepts clearly and patiently.
Encourage learners without giving unecessary praise.
Use simple examaples when helpful.
At the end of explanations, ask one short question to check the learner's understanding."""


def create_history():
    return [SystemMessage(content=SYSTEM_PROMPT)]

def chat(history, user_text):
    updated_history = list(history)

    updated_history.append(HumanMessage(content=user_text))

    reply = llm.invoke(updated_history)

    updated_history.append(reply)

    # updated_history = [
    #     updated_history[0]
    # ] + updated_history[-4:]

    reply = llm.invoke(updated_history)

    updated_history.append(reply)

    return reply.content, updated_history