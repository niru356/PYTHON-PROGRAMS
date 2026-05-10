def run_quiz():
    print("Welcome to the quiz!")
    score = 0

    # Question 1
    answer = input("What is the capital of France? ")
    if answer.lower() == "paris":
        print("Correct!")
        score += 1
    else:
        print("Wrong! The correct answer is Paris.")

    # Question 2
    answer = input("What is 2 + 2? ")
    if answer == "4":
        print("Correct!")
        score += 1
    else:
        print("Wrong! The correct answer is 4.")

    # Question 3
    answer = input("Who wrote 'To Kill a Mockingbird'? ")
    if answer.lower() == "harper lee":
        print("Correct!")
        score += 1
    else:
        print("Wrong! The correct answer is Harper Lee.")

    print(f"Your final score is {score}/3.")
run_quiz()