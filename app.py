import datetime
import random
from prettytable import PrettyTable

def get_priority_value(priority):
    priority = priority.lower()
    if priority == "high":
        return 1
    elif priority == "medium":
        return 2
    elif priority == "low":
        return 3
    else:
        return 4

print("✨ Welcome to Daily Productivity Assistant ✨")
name = input("What is your name? ")

input(f"\nHi {name}! Press Enter to start adding your tasks 💪")

print("\nInstructions:")
print("- Enter Task Name (any text)")
print("- Enter Priority (High / Medium / Low)")
print("- Enter Estimated time in minutes (numbers only)")
print("Type 'done' as task name when finished.\n")

tasks = []

while True:
    task_name = input("Task name (or type 'done' to finish): ").strip()
    if task_name.lower() == "done":
        break
    if not task_name:
        print("⚠ Task name cannot be empty. Try again.")
        continue

    while True:
        priority = input("Priority (High / Medium / Low): ").strip().capitalize()
        if priority in ["High", "Medium", "Low"]:
            break
        else:
            print("⚠ Please type only High, Medium, or Low.")

    while True:
        time_input = input("Estimated time (minutes, numbers only): ").strip()
        if time_input.isdigit():
            time_needed = int(time_input)
            break
        else:
            print("⚠ Please enter numbers only for the time.")

    tasks.append({
        "name": task_name,
        "priority": priority,
        "time": time_needed,
        "sort_value": get_priority_value(priority)
    })

    print("Task added ✔\n")

if not tasks:
    print("\nYou did not add any tasks. Program finished.")
    exit()

tasks.sort(key=lambda x: x["sort_value"])

table = PrettyTable()
table.field_names = ["#", "Task Name", "Priority", "Time (mins)"]

for i, task in enumerate(tasks, start=1):
    table.add_row([i, task["name"], task["priority"], task["time"]])

print("\n🗓 Your Smart Daily Schedule")
print(table)

total_time = sum(task["time"] for task in tasks)
print(f"Total Estimated Time: {total_time} mins")

quotes = [
    "Small steps every day lead to big results.",
    "You don’t need more time. You need more focus.",
    "Done is better than perfect.",
    "Your future self is proud of you already.",
    "Stay consistent. That's the real superpower."
    "Small steps every day lead to big results.",
    "You don’t need more time. You need more focus.",
    "Done is better than perfect.",
    "Your future self is proud of you already.",
    "Stay consistent. That's the real superpower.",
    "Focus on being productive instead of busy.",
    "Discipline is choosing between what you want now and what you want most.",
    "The key is not to prioritize what's on your schedule, but to schedule your priorities.",
    "Great things are done by a series of small things brought together.",
    "Motivation gets you started. Habit keeps you going.",
    "Don’t watch the clock; do what it does. Keep going.",
    "You don’t have to be extreme, just consistent.",
    "Success is the sum of small efforts repeated day in and day out.",
    "Push yourself, because no one else is going to do it for you.",
    "Do something today that your future self will thank you for.",
    "Start where you are. Use what you have. Do what you can.",
    "Focus on progress, not perfection.",
    "Discipline is the bridge between goals and accomplishment.",
    "If it doesn’t challenge you, it won’t change you.",
    "Small progress is still progress. Keep going."
]

quote = random.choice(quotes)
print(f"\n💬 Quote of the day:\n“{quote}”")


today = datetime.date.today()
filename = f"schedule_{today}.txt"
with open(filename, "w") as file:
    file.write(f"Daily Schedule for {name} - {today}\n\n")
    file.write(table.get_string())
    file.write(f"\n\nTotal Estimated Time: {total_time} mins\n\n")
    file.write(f"Quote of the day:\n{quote}\n")

print(f"\n📁 Schedule saved as: {filename}")
