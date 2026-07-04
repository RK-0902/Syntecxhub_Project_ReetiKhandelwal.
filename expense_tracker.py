import csv
import os
from datetime import datetime
from collections import defaultdict

# Optional imports (safe fallback if not installed)
try:
    import pandas as pd
except ImportError:
    pd = None

try:
    import matplotlib.pyplot as plt
except ImportError:
    plt = None


FILE_NAME = "expenses.csv"


# ---------------------------
# Initialize CSV if not exists
# ---------------------------
def init_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["date", "category", "type", "amount"])


# ---------------------------
# Add entry
# ---------------------------
def add_entry():
    date = input("Enter date (YYYY-MM-DD) [default today]: ") or str(datetime.today().date())
    category = input("Enter category: ")
    entry_type = input("Type (income/expense): ").lower()
    amount = float(input("Enter amount: "))

    with open(FILE_NAME, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date, category, entry_type, amount])

    print("✔ Entry added successfully!\n")


# ---------------------------
# Read all data
# ---------------------------
def read_data():
    data = []
    with open(FILE_NAME, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["amount"] = float(row["amount"])
            data.append(row)
    return data


# ---------------------------
# Monthly summary
# ---------------------------
def monthly_summary():
    data = read_data()
    summary = defaultdict(lambda: {"income": 0, "expense": 0})

    for row in data:
        month = row["date"][:7]  # YYYY-MM
        summary[month][row["type"]] += row["amount"]

    print("\n📊 Monthly Summary")
    print("-" * 40)
    for month, values in sorted(summary.items()):
        balance = values["income"] - values["expense"]
        print(f"{month} | Income: {values['income']} | Expense: {values['expense']} | Balance: {balance}")
    print()


# ---------------------------
# Export to CSV / Excel
# ---------------------------
def export_data():
    data = read_data()

    # Export CSV
    export_csv = "exported_expenses.csv"
    with open(export_csv, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["date", "category", "type", "amount"])
        writer.writeheader()
        writer.writerows(data)

    print(f"✔ Exported to {export_csv}")

    # Export Excel (optional)
    if pd:
        df = pd.DataFrame(data)
        df.to_excel("exported_expenses.xlsx", index=False)
        print("✔ Exported to exported_expenses.xlsx")
    else:
        print("⚠ pandas not installed → Excel export skipped")


# ---------------------------
# Chart (Monthly expense vs income)
# ---------------------------
def plot_chart():
    if not plt:
        print("⚠ matplotlib not installed → chart skipped")
        return

    data = read_data()
    summary = defaultdict(lambda: {"income": 0, "expense": 0})

    for row in data:
        month = row["date"][:7]
        summary[month][row["type"]] += row["amount"]

    months = sorted(summary.keys())
    income = [summary[m]["income"] for m in months]
    expense = [summary[m]["expense"] for m in months]

    plt.plot(months, income, label="Income")
    plt.plot(months, expense, label="Expense")
    plt.xticks(rotation=45)
    plt.title("Monthly Income vs Expense")
    plt.legend()
    plt.tight_layout()

    plt.savefig("monthly_chart.png")
    print("✔ Chart saved as monthly_chart.png")


# ---------------------------
# Menu
# ---------------------------
def menu():
    init_file()

    while True:
        print("\n====== Expense Tracker ======")
        print("1. Add Entry")
        print("2. View Monthly Summary")
        print("3. Export Data")
        print("4. Generate Chart")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_entry()
        elif choice == "2":
            monthly_summary()
        elif choice == "3":
            export_data()
        elif choice == "4":
            plot_chart()
        elif choice == "5":
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    menu()