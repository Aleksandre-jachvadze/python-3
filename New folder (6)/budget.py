def main():
    expenses = {}
    
    # Enter expenses
    while True:
        name = input("Expense name (type 'done' to finish): ")
        if name.lower() == "done":
            break
        try:
            value = float(input("Expense value: $"))
            expenses[name] = value
        except ValueError:
            print("Please enter a valid number for expense value.")

    # Enter income
    while True:
        try:
            income = float(input("Enter your total monthly income: $"))
            if income < 0:
                print("Income cannot be negative.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    # Calculate expenses
    total_expenses = sum(expenses.values())
    leftover = income - total_expenses

    print("\nExpense Breakdown:")
    for name, value in expenses.items():
        print(f"{name}: ${value:.2f}")

    if leftover >= 0:
        print(f"You're saving ${leftover:.2f} this month.")
        
        # Savings goal
        try:
            desired = float(input("Enter your desired monthly savings: $"))
            if desired <= leftover:
                print("You can save that amount this month.")
            else:
                print("You cannot save that amount. Not enough leftover money.")
        except ValueError:
            print("Invalid input for savings.")
    else:
        print(f"Your expenses exceed your income by ${-leftover:.2f}. You need to reduce expenses.")

if __name__ == "__main__":
    main()
