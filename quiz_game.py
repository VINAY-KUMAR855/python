# Python quiz game

questios = ("How many elements in periodic table? ",
            "Oxygen atomic number? ",
            "How many bones in human body?",
            "Na atomic number number?")

options =(("A. 116","B. 117","C. 118","D. 119"),
          ("A. 6","B. 7","C. 8","D. 9"),
          ("A. 206","B. 207","C. 208","D. 209"),
          ("A. 11","B. 12","C. 13","D. 14"))

answers = ("C","C","A","A")
guesses = []
score = 0
question_number = 0

for i in questios:
    print("-------------------")
    print(i)
    for j in options[question_number]:
        print(j)
    guess = input("Enter (A,B,C,D): ").upper()
    guesses.append(guess)
    if guess == answers[question_number]:
        score += 1
        print("CORRECT!")
    else:
        print("INCORRECT!")
        print(f"{answers[question_number]} is the correct answer")
    question_number +=1

print("-------------------")
print("      RESULTS      ")
print("-------------------")

print("answers:",end="")
for i in answers:
    print(i,end=" ")
print()

print("Guesses: ",end="")
for i in guesses:
    print(i,end=" ")
print()

score = score/ len(questios) * 100

print(f"Your score is {score}%")
