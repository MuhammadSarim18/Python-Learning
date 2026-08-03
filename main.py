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


# ATM with Functions
# balance = 0;
# tracking_history = []
# def deposit(amount,balance,tracking_history):
#   if(amount<0):
#     print("Enter a valid amount")
#     return balance;
#   else:
#     balance+=amount
#     tracking_history.append(f"deposited {amount}")
#     return balance;

# def withdraw(amount,balance,tracking_history):
#   if (amount>balance):
#     print("Incufficient balance")
#     return balance;
#   else:
#      balance-=amount
#      tracking_history.append(f"withdrew {amount}")
#      return balance;

# def checkBalance(balance):
#    print(f"Your balance is {balance}")

# def transactionHistory(tracking_history):
#    for history in tracking_history:
#       print(history)

# while True:
#   user = input("Enter action: ")
#   if user=="deposit":
#     amount = int(input("Enter amount: "))
#     balance = deposit(amount,balance,tracking_history)
#   elif user=="withdraw":
#     amount = int(input("Enter amount: "))
#     balance = withdraw(amount,balance,tracking_history)
#   elif user=="check balance":
#     checkBalance(balance)
#   elif user=="transaction history":
#     transactionHistory(tracking_history)
#   elif user=="exit":
#       print("Thank you for using our ATM")
#       break

# Calculator With Improvements
# def userInput():
#     while True:
#       try:
#         num1 = int(input("Enter a number: "))
#         break
#       except ValueError:
#         print("Enter a valid number")
        
#     while True:
#       try:
#         num2 = int(input("Enter another number: "))
#         break
#       except ValueError:
#         print("Enter a valid number")
        
#     symbol = input("Enter calculation: ")
#     return num1,num2,symbol

# def calculator(num1,num2,symbol):
#   if symbol == "+":
#     return num1+num2
#   elif symbol == "-":
#     return num1-num2
#   elif(symbol == '*'):
#     return num1*num2
#   elif(symbol == '/'):
#     try:
#       return num1/num2
#     except ZeroDivisionError:
#      print("Cannot divide by zero")
#      return None
#   else:
#      print("Invalid input")


# while True:
#   num1,num2,symbol = userInput()
#   result = calculator(num1,num2,symbol)

#   if result is not None:
#      print(f"Result: {result}")

#   user = input("Do you want to continue? (y/n): ")
#   if user.lower() != "y":
#    break


# To-Do List with file handling
# def loadFile():
#   file = open("tasks.txt", "r")
#   tasks = file.read().splitlines()
#   file.close()
#   return tasks

# def saveFile(tasks):
#   file = open("tasks.txt", "w")
#   for task in tasks:
#     file.write(task + "\n")

# def addTask(task):
#   tasks=loadFile();
#   tasks.append(task)
#   print("Task added successfully")
#   saveFile(tasks)

# def removeTask(task):
#   tasks=loadFile()
#   for work in tasks:
#     if task == work:
#       tasks.remove(work)
#       print("Task removed successfully")
#       saveFile(tasks)


# while True:
#   item = input("Enter: ")
#   operation = input("Enter operation: ")
#   match  operation:
#     case "add":
#       addTask(item)
#     case "remove": 
#       removeTask(item)
#     case "exit":
#       break



