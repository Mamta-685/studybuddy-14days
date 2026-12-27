from studybuddy.chat import create_history, chat
from studybuddy.chains import study_chain

#test 1: Chat
history  = create_history()

reply, history = chat(history, "My name is Alex.")

print("chat test: ")
print(reply)
print("Number of messages : ", len(history))


#test 2: explain
print("\nexplain test: ")

result = study_chain.invoke({
    "level": "college",
    "topic": "python functions"
})

print(result)