"""A friendly menu-driven collection of small tools."""


def simple_calculator():
    """Calculate with two numbers using one of four operations."""
    print("\n--- Simple calculator ---")
    try:
        first = float(input("Enter the first number: "))
        operation = input("Choose +, -, *, or /: ").strip()
        second = float(input("Enter the second number: "))
    except ValueError:
        print("Please enter valid numbers. Returning to the menu.")
        return

    if operation == "+":
        result = first + second
    elif operation == "-":
        result = first - second
    elif operation == "*":
        result = first * second
    elif operation == "/":
        if second == 0:
            print("You cannot divide by zero.")
            return
        result = first / second
    else:
        print("That operation is not supported. Choose +, -, *, or /.")
        return

    print(f"Result: {first:g} {operation} {second:g} = {result:g}")


def todo_list_tool(tasks):
    """Add, view, and remove items from a list that changes while running."""
    while True:
        print("\n--- To-do list ---")
        print("1. View tasks")
        print("2. Add a task")
        print("3. Remove the last task")
        print("4. Return to the main menu")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            if tasks:
                print("Your tasks:")
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")
            else:
                print("Your list is empty for now.")
        elif choice == "2":
            task = input("Enter a task: ").strip()
            if task:
                tasks.append(task)
                print(f"Added: {task}")
            else:
                print("A task cannot be empty.")
        elif choice == "3":
            if tasks:
                removed = tasks.pop()
                print(f"Removed: {removed}")
            else:
                print("There are no tasks to remove.")
        elif choice == "4":
            return
        else:
            print("That choice is not on the to-do menu. Please choose 1-4.")


def even_or_odd_checker():
    """Check whole numbers until the user types done."""
    print("\n--- Even-or-odd checker ---")
    print("Enter a whole number, or type 'done' to return to the menu.")
    while True:
        answer = input("Number: ").strip()
        if answer.lower() == "done":
            return
        try:
            number = int(answer)
        except ValueError:
            print("Please enter a whole number or type 'done'.")
            continue

        if number % 2 == 0:
            print(f"{number} is even.")
        else:
            print(f"{number} is odd.")


def main():
    """Show the menu and run the selected tool until the user quits."""
    tasks = []
    print("Welcome to your Personal Mini-Toolkit!")

    while True:
        print("\n1. Simple calculator")
        print("2. To-do list")
        print("3. Even-or-odd checker")
        print("4. Quit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            simple_calculator()
        elif choice == "2":
            todo_list_tool(tasks)
        elif choice == "3":
            even_or_odd_checker()
        elif choice == "4":
            print("Thanks for using the toolkit. Goodbye!")
            break
        else:
            print("That choice is not on the menu. Please enter a number from 1 to 4.")


if __name__ == "__main__":
    main()
