
# Name: Ayush
# Date: 2024
# Project: Daily Calorie Tracker - Mini Project

import datetime

print("\n==============================================")
print("      DAILY CALORIE TRACKER - CLI TOOL")
print("==============================================")
print("This program helps you track your meals, calories,")
print("compare with your daily limit, and save logs.\n")

# Task 2: Setup & Introduction

meal_names = []
meal_calories = []

num_meals = int(input("How many meals do you want to enter? "))

for i in range(num_meals):
    print(f"\nEnter details for meal {i+1}:")
    name = input("Meal name: ")
    cal = float(input("Calories: "))

    meal_names.append(name)
    meal_calories.append(cal)

# Task 3: Calculations

total_calories = sum(meal_calories)
average_calories = total_calories / len(meal_calories)

daily_limit = float(input("\nEnter your daily calorie limit: "))

# Task 4: Warning System

if total_calories > daily_limit:
    status_msg = "⚠ WARNING: You exceeded your daily calorie limit!"
else:
    status_msg = "✔ GOOD JOB: You are within your daily limit."

# Task 5: Neatly Formatted Output

print("\n==============================================")
print("             DAILY CALORIE REPORT")
print("==============================================")

print("Meal Name\tCalories")
print("----------------------------------------------")

for i in range(len(meal_names)):
    print(f"{meal_names[i]}\t\t{meal_calories[i]}")

print("----------------------------------------------")
print(f"Total:\t\t{total_calories}")
print(f"Average:\t{average_calories:.2f}")
print("----------------------------------------------")
print(status_msg)
print("==============================================\n")

# Task 6: Save Log to File (Bonus)

save_choice = input("Do you want to save the report to a file? (yes/no): ").lower()

if save_choice == "yes":
    filename = "calorie_log.txt"
    with open(filename, "w") as file:
        file.write("DAILY CALORIE TRACKER LOG\n")
        file.write("----------------------------------------\n")
        file.write(f"Timestamp: {datetime.datetime.now()}\n\n")

        file.write("Meal Name\tCalories\n")
        file.write("----------------------------------------\n")

        for i in range(len(meal_names)):
            file.write(f"{meal_names[i]}\t\t{meal_calories[i]}\n")

        file.write("----------------------------------------\n")
        file.write(f"Total:\t\t{total_calories}\n")
        file.write(f"Average:\t{average_calories:.2f}\n")
        file.write("----------------------------------------\n")
        file.write(status_msg + "\n")

    print(f"\nReport saved successfully as {filename}!")

else:
    print("\nReport NOT saved.")

print("\nThank you for using the Daily Calorie Tracker!")
