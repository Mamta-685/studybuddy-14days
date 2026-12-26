from studybuddy.chat import create_history, chat

history = create_history()

print("studybuddy is ready! type 'exit' to stop.\n")

while True:
    user_text = input("You: ")

    if user_text.lower() in {"quit", "exit"}:
        print("Goodbye!")
        break

    reply, history = chat(history, user_text)

    print("\n--- CURRENT HISTORY ---")

    for message in history:
        print(type(message).__name__, ":", message.content)

        print("-----------------------\n")

    print("studdybuddy:", reply)