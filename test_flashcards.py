from studybuddy.chains import make_flashcards

result = make_flashcards("Python functions")

print("topic:", result.topic)

for i, card in enumerate(result.cards, start=1):
    print(f"\nCard {i}")
    print("Q:", card.question)
    print("A:", card.answer)