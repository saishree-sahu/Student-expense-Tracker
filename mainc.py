import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

FILE_NAME = "Student Expenses Record.xlsx"
BUDGET_FILE = "monthly_budget.txt"


# 1. Read Excel File
def load_expenses():

    if not os.path.exists(FILE_NAME):
        print("Excel file not found!")
        return pd.DataFrame(
            columns=["Date", "Category", "Description", "Amount"]
        )

    df = pd.read_excel(FILE_NAME)

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")

    df = df.dropna(subset=["Date", "Amount"])

    return df


# 2. View All Expenses
def view_expenses():

    df = load_expenses()

    print("\n------ ALL EXPENSES ------")

    if df.empty:
        print("No expense records found.")
    else:
        print(df.to_string(index=False))


# 3. Calculate Total Expenses
def total_expenses():

    df = load_expenses()

    if df.empty:
        print("No expense records found.")
        return

    amounts = df["Amount"].to_numpy()

    print("\nTotal Expenses:", np.sum(amounts))

    print("Average Expense:", np.mean(amounts))

    print("Maximum Expense:", np.max(amounts))

    print("Minimum Expense:", np.min(amounts))


# 4. Category Wise Analysis
def category_analysis():

    df = load_expenses()

    if df.empty:
        print("No expense records found.")
        return

    result = df.groupby("Category")["Amount"].sum()

    print("\n------ CATEGORY ANALYSIS ------")

    print(result)

    print("\nHighest Spending Category:")

    print(result.idxmax())


# 5. Monthly Expense Analysis
def monthly_analysis():

    df = load_expenses()

    if df.empty:
        print("No expense records found.")
        return

    df["Month"] = df["Date"].dt.to_period("M")

    result = df.groupby("Month")["Amount"].sum()

    print("\n------ MONTHLY EXPENSES ------")

    print(result)


# 6. Search Expenses by Category
def search_expenses():

    df = load_expenses()

    if df.empty:
        print("No expense records found.")
        return

    category = input("Enter category: ")

    result = df[
        df["Category"].str.casefold() == category.strip().casefold()
    ]

    if result.empty:
        print("No records found.")

    else:
        print(result.to_string(index=False))

        print("\nTotal:", result["Amount"].sum())


# 7. Set Monthly Budget
def set_budget():

    try:

        budget = float(input("Enter monthly budget: "))

        if budget <= 0:
            print("Budget must be greater than zero.")
            return

        with open(BUDGET_FILE, "w") as file:

            file.write(str(budget))

        print("Budget saved successfully!")

    except ValueError:

        print("Enter a valid amount.")


# 8. Check Monthly Budget
def check_budget():

    if not os.path.exists(BUDGET_FILE):

        print("Please set your budget first.")

        return

    with open(BUDGET_FILE, "r") as file:

        budget = float(file.read())

    month = input("Enter month (YYYY-MM): ")

    try:
        selected_month = pd.Period(month, freq="M")
    except ValueError:
        print("Invalid month format.")
        return

    df = load_expenses()

    if df.empty:
        spent = 0
    else:
        spent = df.loc[
            df["Date"].dt.to_period("M") == selected_month,
            "Amount"
        ].sum()

    remaining = budget - spent

    print("\nMonthly Budget:", budget)

    print("Total Spent:", spent)

    print("Remaining Budget:", remaining)

    if remaining < 0:

        print("Warning! Budget exceeded.")

    else:

        print("You are within your budget.")


# 9. Expense Visualization
def show_graphs():

    df = load_expenses()

    if df.empty:
        print("No expense records available.")
        return

    # Pie Chart
    category = df.groupby("Category")["Amount"].sum()
    colors = ["#EF8F93", "#EFCC8F", "#9DEE91", "#9DCAE2", "#969DE8", "#AEA5D9", "#D2ACC1"]
    plt.figure(figsize=(7, 6))

    plt.pie(
        category,
        colors=colors,
        labels=category.index,
        autopct="%1.1f%%"
    )

    plt.title("Category Wise Expenses")

    plt.show()

    # Bar Chart
    df["Month"] = df["Date"].dt.to_period("M")

    monthly = df.groupby("Month")["Amount"].sum()

    plt.figure(figsize=(8, 5))

    monthly.plot(kind="bar")

    plt.title("Monthly Expenses")

    plt.xlabel("Month")

    plt.ylabel("Amount (₹)")

    plt.show()

    # Line Graph
    daily = df.groupby(df["Date"].dt.date)["Amount"].sum()

    plt.figure(figsize=(8, 5))

    plt.plot(daily.index.astype(str), daily.values, marker="o")

    plt.title("Daily Expense Trend")

    plt.xlabel("Date")

    plt.ylabel("Amount (₹)")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.show()


# 10. Main Menu
def main():

    while True:

        print("\n================================")

        print("     STUDENT EXPENSE TRACKER")

        print("================================")

        print("1. View All Expenses")

        print("2. Calculate Total Expenses")

        print("3. Category Wise Analysis")

        print("4. Monthly Expense Analysis")

        print("5. Search Expenses")

        print("6. Display Expense Graphs")

        print("7. Set Monthly Budget")

        print("8. Check Monthly Budget")

        print("9. Exit")

        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":

            view_expenses()

        elif choice == "2":

            total_expenses()

        elif choice == "3":

            category_analysis()

        elif choice == "4":

            monthly_analysis()

        elif choice == "5":

            search_expenses()

        elif choice == "6":

            show_graphs()

        elif choice == "7":

            set_budget()

        elif choice == "8":

            check_budget()

        elif choice == "9":

            print("Thank you for using Student Expense Tracker!")

            break

        else:

            print("Invalid choice. Try again.")


if __name__ == "__main__":

    main()