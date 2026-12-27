import streamlit as st

from langchain_core.messages import HumanMessage, AIMessage

from studybuddy.chat import create_history, chat
from studybuddy.chains import study_chain, make_flashcards


# PAGE CONFIGURATION

st.set_page_config(
    page_title="StudyBuddy",
    page_icon="📚",
    layout="centered"
)
st.title("StudyBuddy")

st.write("Your personal AI study assistant.")
st.sidebar.title("study tools")

topic = st.sidebar.text_input(
    "enter a topic",
    placeholder="e.g. python functions"
)

explain_button = st.sidebar.button("explain")
flashcard_button = st.sidebar.button("flashcards")

if explain_button:
    if topic:
        with st.spinner("preparing your explanation..."):
            result = study_chain.invoke({
                "topic" : topic,
                "level" : "beginner"
            })

        st.subheader(f"explanation : {topic}")
        st.write(result)

    else:
        st.warning("please enter a topic first.")

#Flashcards

if flashcard_button:
    if topic:
        with st.spinner("creating your flashcards.."):
            result = make_flashcards(topic)

        st.subheader(f"Flashcards: {topic}")

        for index, card in enumerate(result.cards, start=1):
            with st.expander(f"Card {index}:; {card.question}"):
                st.write(card.answer)

else:
    st.warning("Please enter a topic first!")
    
#------------ Initialize conversation history----------
if "history" not in st.session_state:
    st.session_state.history = create_history()
#-----------------------------------------------


# if "messages" not in st.session_state:
#     st.session_state.messages = []

# DISPLAY PREVIOUS MESSAGES
for message in st.session_state.history:
    if isinstance(message, HumanMessage):
        st.chat_message("user").write(message.content)

    elif isinstance(message, AIMessage):
        st.chat_message("assistant").write(message.content)


# if prompt := st.chat_input("ask me anything you're studying"):
#     st.session_state.messages.append(
#         {"role": "user", "content": prompt}
#     )

#     st.chat_message("user").write(prompt)

# llm = get_llm()

# response = llm.invoke(
#     st.session_state.messages
# )

# reply = response.content

# st.session_state.messages.append(
#     {"role": "assistant", "content": reply}
# )

# st.chat_message("assistant").write(reply)

# CHAT INPUT

if prompt := st.chat_input("Ask me anything you're studying"):

    st.chat_message("user").write(prompt)

    reply, updated_history = chat(
        st.session_state.history,
        prompt
    )

    st.session_state.history = updated_history

    st.chat_message("assistant").write(reply)

