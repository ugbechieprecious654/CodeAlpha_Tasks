
import requests
import random
import json
import os
from datetime import datetime

# ==============================
# DATA STORAGE
# ==============================

conversation_history = []

if os.path.exists("tasks.json"):
    with open("tasks.json", "r") as file:
        tasks = json.load(file)
else:
    tasks = []

if os.path.exists("learned.json"):
    with open("learned.json", "r") as file:
        learned_answers = json.load(file)
else:
    learned_answers = {}

if os.path.exists("expenses.json"):
    with open("expenses.json", "r") as file:
        expenses = json.load(file)
else:
    expenses = []


# ==============================
# SAVE FUNCTIONS
# ==============================

def save_tasks():
    with open("tasks.json", "w") as file:
        json.dump(tasks, file)


def save_learned():
    with open("learned.json", "w") as file:
        json.dump(learned_answers, file)


def save_expenses():
    with open("expenses.json", "w") as file:
        json.dump(expenses, file)


# ==============================
# EXPENSE TRACKER
# ==============================

def add_expense():
    category = input("Enter expense category: ").strip()

    if not category:
        return "Expense category cannot be empty."

    try:
        amount = float(input("Enter amount spent: "))

        if amount <= 0:
            return "Amount must be greater than zero."

        expense = {
            "category": category,
            "amount": amount,
            "date": datetime.now().strftime("%Y-%m-%d")
        }

        expenses.append(expense)
        save_expenses()

        return f"Expense of ₦{amount:,.2f} added successfully!"

    except ValueError:
        return "Please enter a valid amount."


def show_expenses():
    if not expenses:
        return "You haven't recorded any expenses yet."

    print("\n===== YOUR EXPENSES =====")

    for number, expense in enumerate(expenses, start=1):
        print(
            f"{number}. {expense['category']} - "
            f"₦{expense['amount']:,.2f} "
            f"({expense['date']})"
        )

    return "Here are your recorded expenses."


def total_expenses():
    if not expenses:
        return "You haven't recorded any expenses yet."

    total = sum(expense["amount"] for expense in expenses)

    return f"Your total expenses are ₦{total:,.2f}."


# ==============================
# JOKES, FACTS AND QUOTES
# ==============================

jokes = [
    "Why did the computer go to the doctor? Because it had a virus!",
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why was the Python programmer confused? Because he couldn't find his snake!"
]

facts = [
    "Octopuses have three hearts.",
    "Honey can last for thousands of years when stored properly.",
    "A day on Venus is longer than its year.",
    "Bananas are technically berries.",
    "The human brain contains billions of neurons."
]

quotes = [
    "Small progress every day is still progress.",
    "You do not have to be perfect, just keep going.",
    "Discipline will take you where motivation cannot.",
    "Learn one thing today that your future self will thank you for.",
    "Start where you are. Use what you have. Do what you can."
]


# ==============================
# CALCULATOR
# ==============================

def calculator():
    print("\nLet's calculate something!")

    try:
        num1 = float(input("First number: "))
        operator = input("Operator (+, -, *, /): ")
        num2 = float(input("Second number: "))

        if operator == "+":
            answer = num1 + num2

        elif operator == "-":
            answer = num1 - num2

        elif operator == "*":
            answer = num1 * num2

        elif operator == "/":
            if num2 == 0:
                return "You cannot divide by zero!"

            answer = num1 / num2

        else:
            return "Invalid operator."

        return f"The answer is {answer}"

    except ValueError:
        return "Please enter valid numbers."


# ==============================
# NUMBER GUESSING GAME
# ==============================

def guessing_game():
    secret_number = random.randint(1, 20)
    attempts = 5

    print("\nI'm thinking of a number between 1 and 20.")

    while attempts > 0:
        try:
            guess = int(input("Guess the number: "))

            if guess == secret_number:
                return "Congratulations! You guessed correctly!"

            elif guess < secret_number:
                print("Too low! Try a higher number.")

            else:
                print("Too high! Try a lower number.")

            attempts -= 1
            print("Attempts remaining:", attempts)

        except ValueError:
            print("Please enter a valid number.")

    return f"Game over! The number was {secret_number}."


# ==============================
# TASK MANAGER
# ==============================

def add_task():
    task = input("Enter your task: ").strip()

    if task:
        tasks.append(task)
        save_tasks()
        return "Task added successfully!"

    return "You cannot add an empty task."


def show_tasks():
    if not tasks:
        return "You don't have any tasks yet."

    print("\n===== YOUR TO-DO LIST =====")

    for number, task in enumerate(tasks, start=1):
        print(f"{number}. {task}")

    return "Here are your tasks."


def delete_task():
    if not tasks:
        return "You don't have any tasks yet."

    show_tasks()

    try:
        number = int(input("Enter task number to delete: "))

        if 1 <= number <= len(tasks):
            removed = tasks.pop(number - 1)
            save_tasks()
            return f"Deleted: {removed}"

        return "That task number does not exist."

    except ValueError:
        return "Please enter a valid number."


def sort_tasks():
    if not tasks:
        return "You don't have any tasks yet."

    tasks.sort()
    save_tasks()
    show_tasks()

    return "Your tasks are now arranged A to Z."


# ==============================
# WEATHER CHECKER
# ==============================

def check_weather():
    city = input("Enter city name: ").strip()

    if not city:
        return "Please enter a city name."

    api_key = "YOUR_NEW_OPENWEATHER_API_KEY"

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        data = response.json()

        if response.status_code == 200:
            temperature = data["main"]["temp"]
            description = data["weather"][0]["description"]
            humidity = data["main"]["humidity"]

            return (
                f"Weather in {city.title()}:\n"
                f"Temperature: {temperature}°C\n"
                f"Condition: {description}\n"
                f"Humidity: {humidity}%"
            )

        elif response.status_code == 404:
            return "City not found. Please check the spelling."

        elif response.status_code == 401:
            return "Invalid API key. Please check your OpenWeather key."

        else:
            return "Unable to retrieve weather information."

    except requests.exceptions.RequestException:
        return "Network error. Please check your internet connection."


# ==============================
# TEACH THE BOT
# ==============================

def teach_bot():
    question = input("What question should I learn? ").lower().strip()

    answer = input("What should I answer? ").strip()

    if question and answer:
        learned_answers[question] = answer
        save_learned()

        return "Thank you! I have learnt that."

    return "Question and answer cannot be empty."


# ==============================
# WELCOME FUNCTION
# ==============================

def welcome():
    print("================================")
    print("       WELCOME TO PRECIOUS BOT")
    print("================================")

    name = input("Hello! What's your name? ").strip()

    if not name:
        name = "Friend"

    print(f"\nNice to meet you, {name}!")
    print("I'm Precious Bot, your friendly virtual assistant.")
    print("Type 'help' to see what I can do.")
    print("Type 'bye' to end our conversation.")

    return name


# ==============================
# START THE CHATBOT
# ==============================

name = welcome()

hour = datetime.now().hour

if hour < 12:
    greeting = "Good morning"

elif hour < 17:
    greeting = "Good afternoon"

else:
    greeting = "Good evening"

print(f"\nPrecious Bot: {greeting}, {name}!")

print(
    "Precious Bot:",
    datetime.now().strftime("Today is %A, %B %d, %Y.")
)

print(f"Precious Bot: You have {len(tasks)} task(s) on your to-do list.")

if tasks:
    print(f"Precious Bot: Your first task is: {tasks[0]}")

print("Precious Bot: Fact for you -", random.choice(facts))

print("Precious Bot: Motivation for you -", random.choice(quotes))


# ==============================
# MAIN CHATBOT LOOP
# ==============================

while True:

    user_message = input("\nYou: ").lower().strip()

    if not user_message:
        print("Precious Bot: Please say something!")
        continue

    conversation_history.append("You: " + user_message)

    if user_message in ["hello", "hi", "hey"]:
        response = f"Hello {name}! How are you today?"

    elif "how are you" in user_message:
        response = "I'm doing great! Thanks for asking."

    elif "your name" in user_message:
        response = "I'm Precious Bot, your personal virtual assistant!"

    elif "days in a week" in user_message:
        response = "There are 7 days in a week."

    elif user_message == "4":
        response = datetime.now().strftime(
            "Today is %A, %B %d, %Y. The time is %I:%M %p."
        )

    elif "date" in user_message or "today" in user_message:
        response = datetime.now().strftime(
            "Today is %A, %B %d, %Y."
        )

    elif "time" in user_message:
        response = datetime.now().strftime(
            "The current time is %I:%M %p."
        )

    elif user_message == "11" or "weather" in user_message:
        response = check_weather()

    elif "joke" in user_message or user_message == "2":
        response = random.choice(jokes)

    elif user_message == "1":
        response = f"Hello {name}! What would you like to talk about?"

    elif user_message == "3" or "fact" in user_message:
        response = random.choice(facts)

    elif (
        user_message == "5"
        or "calculator" in user_message
        or "calculate" in user_message
    ):
        response = calculator()

    elif user_message == "6" or "add task" in user_message:
        response = add_task()

    elif "show tasks" in user_message or "my tasks" in user_message:
        response = show_tasks()

    elif "delete task" in user_message or "remove task" in user_message:
        response = delete_task()

    elif "sort tasks" in user_message or "arrange tasks" in user_message:
        response = sort_tasks()

    elif user_message == "7" or "guessing game" in user_message:
        response = guessing_game()

    elif (
        user_message == "8"
        or "coin" in user_message
        or "toss" in user_message
    ):
        response = "The coin landed on " + random.choice(
            ["Heads", "Tails"]
        ) + "!"

    elif "clear tasks" in user_message:
        tasks.clear()
        save_tasks()
        response = "Your to-do list has been cleared."

    elif user_message == "9" or "history" in user_message:
        print("\n===== CONVERSATION HISTORY =====")

        for message in conversation_history:
            print(message)

        continue

    elif user_message == "10" or user_message == "teach":
        response = teach_bot()

    elif user_message in learned_answers:
        response = learned_answers[user_message]

    elif "happy" in user_message:
        response = "That's wonderful! Keep smiling!"

    elif "sad" in user_message:
        response = "I'm sorry you're feeling sad. I hope things get better."

    elif "tired" in user_message:
        response = "You deserve some rest. Take care of yourself!"

    elif user_message == "12" or "add expense" in user_message:
        response = add_expense()

    elif user_message == "13" or "show expenses" in user_message:
        response = show_expenses()

    elif user_message == "14" or "total expenses" in user_message:
        response = total_expenses()

    elif "help" in user_message or "what can you do" in user_message:
        response = """
Here are some things I can do:

1. Chat with you.
2. Tell jokes.
3. Share interesting facts.
4. Tell you the date and time.
5. Calculate numbers.
6. Add a task.
7. Play a number guessing game.
8. Toss a coin.
9. Show conversation history.
10. Teach me a new question.
11. Check the weather.
12. Add an expense.
13. Show all expenses.
14. Calculate total expenses.

Other commands:
- Show tasks
- Delete task
- Arrange tasks
- Clear tasks

Type the relevant number or command to get started!
"""

    elif user_message in ["bye", "goodbye", "exit"]:
        response = f"Goodbye {name}! It was lovely chatting with you."

        print("Precious Bot:", response)
        break

    else:
        response = "I'm still learning! Type 'teach' to teach me that question."

    print("Precious Bot:", response)

    conversation_history.append("Precious Bot: " + response)
