import json
from datetime import date 
from datetime import date, timedelta

habits = []

def add_habit():
    name = input("Enter habit name: ")
    habit = {
        "name": name,
        "completed_dates": []
    }
    habits.append(habit)
    save_habits()


def load_habits():
    global habits 
    try:
        with open("habits.json", "r") as file:
            habits = json.load(file)
    except FileNotFoundError:
        habits = []


def view_habits():
    if len(habits) == 0:
        print("No habits yet. Add one first!")
        return
    today = str(date.today())
    print("\nYour habits:")
    for i, habit in enumerate(habits):
        status = "✅" if today in habit["completed_dates"] else "❌"
        print(f"  {i + 1}. {habit['name']} {status}")


def save_habits():
    with open("habits.json", "w") as file:
        json.dump(habits, file, indent=2)


def mark_done():
    view_habits()
    if len(habits) == 0:
        return
    pick = input("which habit did you complete today? ")
    try:
        index = int(pick) - 1 
        if index < 0 or index >= len(habits):
            print("Invalid number.")
            return
        today = str(date.today())
        if today in habits[index]["completed_dates"]:
            print("Already marked done today!")
        else:
            habits[index]["completed_dates"].append(today)
            save_habits()
            print(f"'{habits[index]['name']}' marked done for {today}! ✅")
    except ValueError:
        print("Please enter a number.")


def view_streaks():
    if len(habits) == 0:
        print("No habits yet. Add one first!")
        return
    print("\nYour Streaks:")
    for habit in habits:
        streak = 0 
        check_date = date.today()
        while str(check_date) in habit["completed_dates"]:
            streak += 1
            check_date -= timedelta(days=1)
        print(f" {habit['name']}: {streak} day(s) 🔥")


def reset_habits():
    if len(habits) == 0:
        print("No habits to reset!")
        return
    confirm = input("reset all progress? This cannot be undone! (yes/no): ")
    if confirm.lower() == "yes":
        for habit in habits:
            habit["completed_dates"] = []
        save_habits()
        print("All progress has been reset! Fresh start! 🆕")
    else:
        print("Reset cancelled.")


def show_menu():
    print("\n=== Habit Tracker ===")
    print("1. Add a habit")
    print("2. View habits")
    print("3. Mark habit done")
    print("4. View streaks")
    print("5. Reset all progress")
    print("6. Quit")


def main():
    while True:
        show_menu()
        choice = input("\nPick an option (1-6): ")

        if choice == "1":
            add_habit()
        elif choice == "2":
            view_habits()
        elif choice == "3":
            mark_done()
        elif choice == "4":
            view_streaks()
        elif choice == "5":
            reset_habits()
        elif choice == "6":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice. Please pick 1-6.")

load_habits()
main()