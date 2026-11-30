# 1% Better - Personal Wellness, Habit and Task Tracker

import datetime   # Library used to get today's date

# Data structures
scores = []                   # List: stores wellness scores
tasks = []                    # List: stores to-do tasks
habits = {}                   # Dictionary: stores habit_name : streak
done_today = set()            # Set: tracks habits already completed today
TARGETS = (8, 8, 30, 4)       # Tuple: fixed daily targets (sleep, water, exercise, study)


# ---------- Helper Functions ----------
def get_number(question, min_val, max_val):
    """Safely get a number within a valid range (Exception Handling)."""
    while True:
        try:
            num = float(input(question))
            if num < min_val or num > max_val:
                print(f"Please enter a number between {min_val} and {max_val}.")
            else:
                return num
        except ValueError:
            print("Oops! Please enter a valid number.")


def show_score_bar(score):
    """Display a simple visual progress bar for the score."""
    filled = int(score // 10)
    empty = 10 - filled
    bar = "#" * filled + "-" * empty
    print(f"Score Bar : [{bar}] {score}/100")


# ---------- 1. Wellness Log ----------
def log_wellness():
    print("\n--- Today's Wellness Log ---")
    sleep = get_number("Hours slept (0-24): ", 0, 24)
    water = get_number("Glasses of water (0-25): ", 0, 25)
    exercise = get_number("Minutes of exercise (0-300): ", 0, 300)
    study = get_number("Hours of study/work (0-24): ", 0, 24)
    mood = get_number("Mood today (1 to 5): ", 1, 5)

    score = 0

    if sleep >= TARGETS[0]:
        score = score + 25
    else:
        score = score + (sleep / TARGETS[0]) * 25

    if water >= TARGETS[1]:
        score = score + 20
    else:
        score = score + (water / TARGETS[1]) * 20

    if exercise >= TARGETS[2]:
        score = score + 20
    else:
        score = score + (exercise / TARGETS[2]) * 20

    if study >= TARGETS[3]:
        score = score + 20
    else:
        score = score + (study / TARGETS[3]) * 20

    score = score + (mood / 5) * 15
    score = round(score, 1)

    scores.append(score)

    # Save today's score to a text file (File Handling)
    today = datetime.date.today()
    file = open("wellness_log.txt", "a")
    file.write(f"{today} | Score: {score}/100 | Sleep: {sleep}h | Water: {water} | Exercise: {exercise}m\n")
    file.close()

    print("\n--- Today's Result ---")
    show_score_bar(score)

    if score >= 80:
        print("Feedback  : Amazing day! You are crushing your goals.")
    elif score >= 50:
        print("Feedback  : Good effort! One small tweak will make tomorrow even better.")
    else:
        print("Feedback  : Tough day, and that's okay. Rest up and aim for 1% better tomorrow!")

    print("(Saved to wellness_log.txt)")


# ---------- 2. View Saved History ----------
def view_saved_logs():
    print("\n--- Saved Wellness History ---")
    try:
        file = open("wellness_log.txt", "r")
        data = file.read()
        file.close()
        if data.strip() == "":
            print("No logs saved yet.")
        else:
            print(data)
    except FileNotFoundError:
        print("No saved file found yet. Log your wellness first (Option 1)!")


# ---------- 3, 4, 5. Habit Tracker ----------
def add_habit():
    print("\n--- Add a New Habit ---")
    name = input("What habit do you want to build? ").strip()
    if name == "":
        print("Habit name cannot be empty.")
    elif name in habits:
        print("You already added this habit.")
    else:
        habits[name] = 0
        print(f"Habit '{name}' added!")


def mark_habit():
    if len(habits) == 0:
        print("\nYou don't have any habits yet. Use Option 3 to add one.")
        return

    print("\n--- Mark Habit Done ---")
    for h in habits:
        status = "Done today" if h in done_today else "Pending"
        print(f"- {h} (Streak: {habits[h]} days | {status})")

    name = input("\nType the habit name you finished: ").strip()
    if name in habits:
        if name in done_today:
            print("You already marked this habit done today!")
        else:
            habits[name] = habits[name] + 1
            done_today.add(name)
            print(f"Awesome! Your streak for '{name}' is now {habits[name]} day(s).")
    else:
        print("Habit not found. Please check the spelling.")


def show_habits():
    if len(habits) == 0:
        print("\nNo habits added yet.")
        return

    print("\n--- My Habits ---")
    for h in habits:
        status = "Done" if h in done_today else "Not yet"
        print(f"- {h} | Streak: {habits[h]} day(s) | Today: {status}")


# ---------- 6, 7. Task Manager ----------
def add_task():
    print("\n--- Add a Task ---")
    t = input("Enter your task: ").strip()
    if t == "":
        print("Task cannot be empty.")
    else:
        tasks.append(t)
        print(f"Task '{t}' added to your list!")


def show_tasks():
    if len(tasks) == 0:
        print("\nNo pending tasks. You're all caught up!")
        return

    print("\n--- To-Do List ---")
    for i in range(len(tasks)):
        print(f"{i + 1}. {tasks[i]}")

    try:
        num = int(input("\nEnter task number to mark done (or 0 to go back): "))
        if num == 0:
            return
        elif num >= 1 and num <= len(tasks):
            removed = tasks.pop(num - 1)
            print(f"Completed and removed: '{removed}'")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


# ---------- 8. 1% Better Check ----------
def check_progress():
    print("\n--- 1% Better Progress Check ---")
    if len(scores) == 0:
        print("Log your wellness first (Option 1) so I can check your progress.")
        return

    latest = scores[-1]
    avg = round(sum(scores) / len(scores), 1)

    show_score_bar(latest)
    print(f"Average Score ({len(scores)} log/s): {avg}/100")

    if len(scores) >= 2:
        last = scores[-2]
        diff = round(latest - last, 1)
        if diff > 0:
            print(f"Progress  : Up by +{diff} points from last time! Keep going!")
        elif diff == 0:
            print("Progress  : Same score as last time. Aim for one small win tomorrow!")
        else:
            print(f"Progress  : Down by {abs(diff)} points. Reset and aim 1% higher tomorrow!")
    else:
        print("Progress  : Log one more entry to compare your improvement.")

    print("\nThe power of 1% every day for a year:")
    print("  1% better daily =", round(1.01 ** 365, 2), "x better")
    print("  1% worse daily  =", round(0.99 ** 365, 2), "x worse")


# ---------- Main Menu Loop ----------
while True:
    print("\n========== 1% BETTER ==========")
    print("1. Log today's wellness")
    print("2. View saved wellness history")
    print("3. Add a habit")
    print("4. Mark habit done")
    print("5. View habits")
    print("6. Add a task")
    print("7. View / finish tasks")
    print("8. Check 1% progress")
    print("9. Exit")
    print("===============================")

    choice = input("Choose an option (1-9): ").strip()

    if choice == "1":
        log_wellness()
    elif choice == "2":
        view_saved_logs()
    elif choice == "3":
        add_habit()
    elif choice == "4":
        mark_habit()
    elif choice == "5":
        show_habits()
    elif choice == "6":
        add_task()
    elif choice == "7":
        show_tasks()
    elif choice == "8":
        check_progress()
    elif choice == "9":
        print("\nSee you tomorrow! Keep getting 1% better.")
        break
    else:
        print("\nPlease pick a number between 1 and 9.")

    # Pause so you can read the output before the menu comes back
input("\nPress Enter to return to the menu...")