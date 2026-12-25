from studybuddy.chains import make_quiz

quiz = make_quiz("Python for ai engineering")

score = 0

for i, question in enumerate(quiz.questions, start=1):
    print(f"\nQuestion {i}: {question.question}")

    for index, option in enumerate(question.options):
        print(f"{index}.{option}")

    while True:
        answer = input("Your answer (0-3): ")

        if answer in ["0", "1", "2", "3"]:
            break

        print("enter a number between 0 and 3.")

    if int(answer) == question.correct_index:
        print("Correct!")
        score +=1

    else:
        correct = question.options[question.correct_index]
        print(f"Incorrect. Correct answer: {correct}")

print(f"\n Your final score: {score}/{len(quiz.questions)}")