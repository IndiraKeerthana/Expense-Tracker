import csv
import math
from datetime import datetime
from collections import defaultdict

FILENAME = 'expenses.csv'

def validate_expense(date, category, amount):
    if datetime.strptime(date, "%Y-%m-%d").strftime("%Y-%m-%d") != date:
        raise ValueError("Date must be YYYY-MM-DD.")
    value = float(amount)
    if not category.strip() or not math.isfinite(value) or value <= 0:
        raise ValueError("Enter a category and a positive finite amount.")
    return value


# 📁 Create the CSV file if it's missing
def init_file():
    try:
        with open(FILENAME, 'x', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['Date', 'Category', 'Amount', 'Note'])
    except FileExistsError:
        pass  # Already exists, no need to touch it

# ➕ Add a new expense
def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category (e.g., Food, Travel): ")
    amount = input("Enter amount: ")
    note = input("Add a short note (optional): ")

    try:
        amount = validate_expense(date, category, amount)
    except ValueError:
        print("Invalid date, category, or amount. Expense not recorded.")
        return
    with open(FILENAME, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, note])
    print(" Expense recorded!")

# 📃 Display all recorded expenses with aligned table format
def view_expenses():
    print("\n All Expenses:")
    try:
        with open(FILENAME, 'r') as file:
            reader = csv.reader(file)
            for i, row in enumerate(reader):
                if len(row) != 4:
                    print("Skipping malformed row.")
                    continue
                if i == 0:
                    print(f"{row[0]:<12} | {row[1]:<10} | {row[2]:<8} | {row[3]}")
                    print("-" * 50)
                else:
                    try:
                        amount = validate_expense(row[0], row[1], row[2])
                    except ValueError:
                        print("Skipping malformed row.")
                        continue
                    print(f"{row[0]:<12} | {row[1]:<10} | ₹{amount:<7.2f} | {row[3]}")
    except FileNotFoundError:
        print(" No expenses file found yet.")

# 📊 Summarize spending by category and by month
def summarize_expenses():
    total = 0.0
    category_totals = defaultdict(float)
    monthly_totals = defaultdict(float)

    try:
        with open(FILENAME, 'r') as file:
            reader = csv.reader(file)
            headers = next(reader, [])
            if len(headers) != 4:
                print("No valid expense header found.")
                return
            print("\n Stored Expenses:")
            print(f"{headers[0]:<12} | {headers[1]:<10} | {headers[2]:<8} | {headers[3]}")
            print("-" * 50)

            for row in reader:
                try:
                    date_str, category, raw_amount, note = row
                    amount = validate_expense(date_str, category, raw_amount)
                    total += amount
                    category_totals[category] += amount

                    month = datetime.strptime(date_str, '%Y-%m-%d').strftime('%Y-%m')
                    monthly_totals[month] += amount

                    print(f"{date_str:<12} | {category:<10} | ₹{amount:<7.2f} | {note}")
                except ValueError:
                    print("Skipping malformed entry.")

        print(f"\n Total Spent: ₹{total:.2f}")

        print("\n Spending by Category:")
        for category, amt in category_totals.items():
            print(f"  - {category}: ₹{amt:.2f}")

        print("\n Spending by Month:")
        for month, amt in sorted(monthly_totals.items()):
            print(f"  - {month}: ₹{amt:.2f}")

    except FileNotFoundError:
        print(" No expenses file found yet.")

# 🎮 Main user interface loop
def main():
    init_file()
    while True:
        print("\n=== Expense Tracker Menu ===")
        print("1️⃣  Add Expense")
        print("2️⃣  View Expenses")
        print("3️⃣  Summarize Expenses")
        print("4️⃣  Exit")
        choice = input("Pick an option (1–4): ")

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            summarize_expenses()
        elif choice == '4':
            print(" Thanks for using the expense tracker. Happy saving!")
            break
        else:
            print(" Invalid choice. Try again!")

if __name__ == "__main__":
    main()
