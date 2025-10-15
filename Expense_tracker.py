import csv
from datetime import datetime
import os

# CSV file name
FILE_NAME = "expenses.csv"

# Create file with headers if it doesn't exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount", "Note"])

# Function to add an expense
def add_expense():
    date = datetime.now().strftime("%Y-%m-%d")
    category = input("Enter category (Food, Travel, Shopping, etc.): ")
    amount = float(input("Enter amount: ₹"))
    note = input("Enter note (optional): ")

    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, note])

    print("\n✅ Expense added successfully!\n")

# Function to view expenses by category
def view_summary():
    expenses = {}
    total = 0

    with open(FILE_NAME, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            category = row["Category"]
            amount = float(row["Amount"])
            total += amount
            expenses[category] = expenses.get(category, 0) + amount

    print("\n📊 Expense Summary by Category:")
    for cat, amt in expenses.items():
        print(f"  {cat}: ₹{amt:.2f}")
    print(f"\n💰 Total Expenses: ₹{total:.2f}\n")

# Menu
def main():
    while True:
        print("=== 💸 Expense Tracker ===")
        print("1. Add Expense")
        print("2. View Summary")
        print("3. Exit")
        choice = input("Enter choice (1/2/3): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_summary()
        elif choice == "3":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice, please try again.\n")

if __name__ == "__main__":
    main()
