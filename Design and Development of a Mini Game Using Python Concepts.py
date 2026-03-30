import random

questions = [
    ("What is 5 + 3?", 8),
    ("What is 10 - 4?", 6),
    ("What is 6 * 2?", 12),
    ("What is 9 / 3?", 3)
]

player = {
    "name": "",
    "score": 0
}

asked_questions = set()
bonus_points = (5,)  # Tuple

print("Welcome to Smart Quiz Game")
player["name"] = input("Enter your name: ")

while len(asked_questions) < len(questions):
    question = random.choice(questions)

    if question in asked_questions:
        continue

    asked_questions.add(question)

    print("\nQuestion:", question[0])
    answer = float(input("Your answer: "))

    if answer == question[1]:
        print("Correct!")
        player["score"] += bonus_points[0]
    else:
        print("Wrong! Correct answer is", question[1])

    print("Current Score:", player["score"])

print("\nBonus Calculator Round")

num1 = float(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /): ")
num2 = float(input("Enter second number: "))

if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Cannot divide by zero"
else:
    result = "Invalid operator"

print("Calculator Result:", result)

print("\nGame Over")
print("Final Score of", player["name"], "is", player["score"])
