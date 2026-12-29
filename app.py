
import streamlit as st

from langchain_core.messages import HumanMessage, AIMessage

from studybuddy.chat import create_history, chat
from studybuddy.chains import (
    study_chain,
    make_flashcards,
    summarise_documents
)
from studybuddy.loaders import load_all


# PAGE CONFIGURATION

st.set_page_config(
    page_title="StudyBuddy",
    page_icon="📚",
    layout="centered"
)

st.title("StudyBuddy")
st.write("Your personal AI study assistant.")


# SIDEBAR STUDY TOOLS

st.sidebar.title("Study Tools")

topic = st.sidebar.text_input(
    "Enter a topic",
    placeholder="e.g. Python functions"
)

explain_button = st.sidebar.button("Explain")
flashcard_button = st.sidebar.button("Flashcards")
summarise_button = st.sidebar.button("Summarise my notes")


# EXPLANATION

if explain_button:
    if topic:
        with st.spinner("Preparing your explanation..."):
            result = study_chain.invoke({
                "topic": topic,
                "level": "beginner"
            })

        st.subheader(f"Explanation: {topic}")
        st.write(result)

    else:
        st.warning("Please enter a topic first!")


# FLASHCARDS

if flashcard_button:
    if topic:
        with st.spinner("Creating your flashcards..."):
            result = make_flashcards(topic)

        st.subheader(f"Flashcards: {topic}")

        for index, card in enumerate(result.cards, start=1):
            with st.expander(f"Card {index}: {card.question}"):
                st.write(card.answer)

    else:
        st.warning("Please enter a topic first!")


# DOCUMENT SUMMARISATION

if summarise_button:
    with st.spinner("Reading and summarising your documents..."):

        documents = load_all("data")

        if documents:
            summary = summarise_documents(documents)

            st.subheader("Your Notes Summary")
            st.write(summary)

        else:
            st.warning("No PDF or text documents found in data/.")


# INITIALISE CONVERSATION HISTORY

if "history" not in st.session_state:
    st.session_state.history = create_history()


# DISPLAY PREVIOUS MESSAGES

for message in st.session_state.history:

    if isinstance(message, HumanMessage):
        st.chat_message("user").write(message.content)

    elif isinstance(message, AIMessage):
        st.chat_message("assistant").write(message.content)


# CHAT INPUT

if prompt := st.chat_input("Ask me anything you're studying"):

    st.chat_message("user").write(prompt)

    reply, updated_history = chat(
        st.session_state.history,
        prompt
    )

    st.session_state.history = updated_history

    st.chat_message("assistant").write(reply)
