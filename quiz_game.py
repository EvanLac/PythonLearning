#*********************
def new_game():

    guesses = []
    correct_guesses = 0
    question_num = 1

    for key in questions:
        print("*********************")
        print(key)
        for i in options[question_num - 1]:
            print(i)

        guess = input("Enter (A, B, C or D): ")
        guess = guess.upper()
        guesses.append(guess)

        correct_guesses += check_answer(questions.get(key), guess)
        question_num += 1

    display_score(correct_guesses, guesses)
#*********************
def check_answer(answer, guess):

    if answer == guess:
        print("Correct!")
        return 1
    else:
        print("Wrong!")
        return 0

#*********************
def display_score(correct_guesses, guesses):
    print("*********************")
    print("Results")
    print("*********************")
    print("Answers: ", end="")
    for i in questions:
        print(questions.get(i), end=" ")
    print()

    print("Guesses: ", end="")
    for i in guesses:
        print(i, end=" ")
    print()

    score = int((correct_guesses /len(questions))*100)
    print("Your score is " + str(score) + "%")

#*********************
def play_again():
    response = input("Do you want to play again? (yes/no): ")
    response = response.upper()

    if response == "yes":
        return True
    else:
        return False

#*********************

questions = {
    "Why is life a bitch?: ": "A",
    "Why so many questions?: ": "B",
    "Why does Evan like Sonia?: ": "C",
    "Is the Earth round?: ": "A"
}

options = [["A. Because it requires money", "B. Why do you ask?", "C. Life is great though?", "D. Who knows at this point"],
          ["A. Beats me", "B. Because you are playing a game", "C. its not your turn", "D. because lol"],
          ["A. Yes", "B. because he can 🤨", "C. Shes an amazing, kind, beautiful woman that cares so much and tries so hard", "D. uhhhhhhhh ask him?"],
          ["A. Obviously", "B. No wtf its flat??", "C. Earth is a donut", "D. What's Earth?"]]

new_game()

while play_again():
    new_game()

print("Bye!")




