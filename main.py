# Calculator
# num1 = int(input("Enter a number: "))
# num2 = int(input("Enter another number: "))
# symbol = input("Enter calculation: ")
# if symbol == "+":
#   print (num1+num2)
# elif symbol == "-":
#   print(num1-num2)
# elif(symbol == '*'):
#   print(num1*num2)
# elif(symbol == '/'):
#   print(num1/num2)

# Number Guessing Game
# import random
# secret = random.randint(1, 5)
# guess = int(input("Enter the number: "))
# if guess == secret:
#   print("You win")
# else:
#   print("You lose")


# Rock Paper Scissors
# import random
# comp = random.randint(1,3)
# user = input("Enter: ")
# rock = 1
# paper =2
# scissor = 3
# if user=="rock" and comp == 2:
#   print(f"You choose {user} and computer choose paper \nComputer win")
# elif user=="paper" and comp == 3:
#   print(f"You choose {user} and computer choose scissor \nComputer win")
# elif user=="scissor" and comp == 1:
#   print(f"You choose {user} and computer choose rock \nComputer win")
# elif user=="scissor" and comp == 2:
#   print(f"You choose {user} and computer choose paper \nYou win")
# elif user=="rock" and comp == 3:
#   print(f"You choose {user} and computer choose scissor \nYou win")
# elif user=="paper" and comp == 1:
#  print(f"You choose {user} and computer choose rock \nYou win")
# elif user==comp:
#   print("Draw")
# else:
#   print("Invalid input")


# Quiz Game
# questions = [
#     {
#       "question": 'Which planet in our solar system is known as the "Red Planet"?',
#       "options": "A) Venus | B) Mars | C) Jupiter | D) Saturn",
#       "answer": "B"
#     },

#     {
#       "question": "What is the largest type of mammal alive on Earth today?",
#       "options": "A) Elephant | B) Blue Whale | C) Giraffe | D) Polar Bear",
#       "answer": "B"
#     },

#     {
#       "question": "Which country is home to the famous ancient Pyramids of Giza?",
#       "options": "A) Greece | B) Egypt | C) Mexico | D) China",
#       "answer": "B"
#     }
#   ]

# score =0;
# for question in questions:
#   print (question["question"])
#   print (question["options"])
#   answer = input("Enter your answer: ")
#   if answer == question["answer"]:
#     score += 1
#     print("Correct")
#   else:
#     print("Incorrect")

# print(f"Your score is {score}/3")


# To-Do List
# todo = ["buy groceries", "finish homework"]
# for task in todo:
#   print(task)

# while True:
#   item = input("Enter: ")
#   operation = input("Enter operation: ")
#   match  operation:
#     case "add":
#       todo.append(item)
#       print(todo)
#     case "remove": 
#       for work in todo:
#         if item == work:
#           todo.remove(work)
#           print(todo)
#     case "exit":
#       break


# Password Generator
# import string
# import random

# lowCase = string.ascii_lowercase
# upCase = string.ascii_uppercase
# digits = string.digits
# symbols = string.punctuation

# masterBox = lowCase+upCase+digits+symbols

# passLength = input("How many characters long do you want your password? ")
# comp = random.randint(1,94)
# password = ""
# for i in range(int(passLength)):
#    password += masterBox[comp]
#    comp = random.randint(1,94)
# print(f"Your password is {password}")


# Word Counter
# sentence = input("Enter scentence: ")
# ScenLength = len(sentence)
# print(ScenLength)
# if " " in sentence:
#   print(f"There is {sentence.count(' ')} in your sentence")

# Simple ATM
# balance = 1000;
# while True:
#   action =  input("Enter action: ")
#   if action == "deposit":
#     amount = int(input("Enter ther amount: "))
#     balance += amount;
#     print(f"Your balance is {balance}")
#   elif (action == "withdraw"):
#    amount = int(input("Enter ther amount: "))
#    balance -= amount;
#    print(f"Your balance is {balance}")
#   elif(action == "check balance"):
#     print(f"Your balance is {balance}")
#   elif(action == "exit"):
#     break


# Practice Questions:

# for i in range(1,100):
#   if i%2==0:
#     print(f"{i} is even")
#   else:
#     print(f"{i} is odd")

# input = int(input("Enter a number: "))
# if (input%2==0):
#    print("Even")
# elif (input%2!=0):
#    print("Odd")


