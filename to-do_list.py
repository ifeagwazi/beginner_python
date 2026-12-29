tasks = []

while True:
    task = input("What are your tasks for today? (q to quit): ")
    if task.lower() == "q":
        break
    tasks.append(task)

print("Your Tasks:")
for number, task in enumerate(tasks, start=1):
    print(f"{number}. {task}")

choice = input("\nEnter the number of the task to remove: ")

if choice.isdigit() and 1 <= int(choice) <= len(tasks):
    removed = tasks.pop(int(choice) - 1)
    print(f"Removed: {removed}")
else:
    print("There's no task with that number.")

for number, task in enumerate(tasks, start=1):
    print(f"{number}. {task}")
