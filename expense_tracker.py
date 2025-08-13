import sqlite3
from datetime import datetime
import csv

# Connect to SQLite database
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

# Create table if it doesn't exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT NOT NULL,
    amount REAL NOT NULL,
    date TEXT NOT NULL
)
""")
conn.commit()

# Add Expense
def add_expense():
    category = input("Enter category (Food, Travel, etc.): ")
    amount = float(input("Enter amount: "))
    date = input("Enter date (YYYY-MM-DD) or press Enter for today: ")
    if not date:
        date = datetime.now().strftime("%Y-%m-%d")
    cursor.execute("INSERT INTO expenses (category, amount, date) VALUES (?, ?, ?)",
                   (category, amount, date))
    conn.commit()
    print("✅ Expense added successfully!")

# View All Expenses
def view_expenses():
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()
    if rows:
        print("\nID | Category | Amount | Date")
        print("-" * 35)
        for row in rows:
            print(f"{row[0]} | {row[1]} | ₹{row[2]:.2f} | {row[3]}")
    else:
        print("⚠ No expenses found.")

# View Total Expenses
def total_expenses():
    cursor.execute("SELECT SUM(amount) FROM expenses")
    total = cursor.fetchone()[0]
    if total:
        print(f"\n💰 Total spent: ₹{total:.2f}")
    else:
        print("⚠ No expenses recorded.")

# Delete an Expense
def delete_expense():
    expense_id = input("Enter Expense ID to delete: ")
    cursor.execute("DELETE FROM expenses WHERE id=?", (expense_id,))
    conn.commit()
    print("🗑 Expense deleted successfully!")

# Filter by Category
def filter_by_category():
    category = input("Enter category to filter: ")
    cursor.execute("SELECT * FROM expenses WHERE category=?", (category,))
    rows = cursor.fetchall()
    if rows:
        print("\nID | Category | Amount | Date")
        print("-" * 35)
        for row in rows:
            print(f"{row[0]} | {row[1]} | ₹{row[2]:.2f} | {row[3]}")
    else:
        print("⚠ No expenses found for this category.")

# Export to CSV
def export_to_csv():
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()
    with open("expenses.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Category", "Amount", "Date"])
        writer.writerows(rows)
    print("📂 Data exported to expenses.csv")

# Main Program
def main():
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Total Expenses")
        print("4. Delete Expense")
        print("5. Filter by Category")
        print("6. Export to CSV")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expenses()
        elif choice == "4":
            delete_expense()
        elif choice == "5":
            filter_by_category()
        elif choice == "6":
            export_to_csv()
        elif choice == "7":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please try again.")

    conn.close()

if __name__ == "__main__":
    main()
