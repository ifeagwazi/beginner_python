questions = [
    ["How many Grammys has Drake won?"],
    ["Who did Drake lose Best New Artist to in the 2011's Grammy awards?"],
    ["How many studio albums has Drake published?"],
    ["When did Drake's most recent album 'ICEMAN' drop?"],
    ["What is Drake's most streamed album?"]
]

options = [
    ["A. 7", "B. 14", "C. 5", "D. 11"],
    ["A. Esparanza Spalding", "B. Justin Beiber", "C. Florence & The Machine", "D. Mumford & Sons"],
    ["A. 20", "B. 11", "C. 14", "D. 16"],
    ["A. May 8th, 2026", "B. April 15th, 2026", "C. May 15th, 2026", "D. April 8th, 2026"],
    ["A. More Life", "B. Views", "C. Take Care", "D. Scorpion"]
]

question_num = 0
answers = ["C", "A", "B", "C", "B"]
guess = []
score = 0

for question in questions:
    print("------------------------")
    print(question)
    for option in options[question_num]:
        print(option)
    guesss = input("Take a guess: ").upper()
    if guesss == answers[question_num]:
        print("CORRECT!")
        guess.append(guesss)
        score += 1
    else:
        print("INCORRECT!")
        print(f"The correct answer is {answers[question_num]}")
    question_num += 1
print()
print("-------------------")
print("      RESULTS      ")
print("-------------------")
print(guess)
print(answers)

result = (score / question_num) * 100
print(f"You scored {result}%")

