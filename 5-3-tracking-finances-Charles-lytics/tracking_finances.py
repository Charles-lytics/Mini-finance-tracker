# TO-DO Calculate gross pay
def calculate_gross_pay():
    try:
        hours_worked = float(input("How many hours did you work?: "))
        hourly_wage = float(input("What is your hourly wage?: "))
    except ValueError:
        print("Please enter valid numbers for hours and wage.")
        return 0.0

    gross_pay = hours_worked * hourly_wage


# TO-DO Calculate withholding
    federal_tax = gross_pay * 0.10
    state_tax = gross_pay * 0.05
    social_security_tax = gross_pay * 0.062
    

#TO-DO Calculate Net Pay
    net_pay = gross_pay - (federal_tax + state_tax + social_security_tax)
    print(f"Gross Pay: ${gross_pay:.2f} ({hours_worked} hours @ ${hourly_wage:.2f}/hr)")
    print(f"Federal Tax: ${federal_tax:.2f}")
    print(f"State Tax: ${state_tax:.2f}")
    print(f"Social Security Tax: ${social_security_tax:.2f}")
    print(f"Net Pay: ${net_pay:.2f}")

    return net_pay


# TO-DO Create your menu and program
def transaction(transactions):
    while True:
        transaction_name = input("Enter the transaction name: ")
        try:
            transaction_amount = float(input("Enter the transaction amount (use negative sign for expense): "))
        except ValueError:
            print("Please enter a valid number for the transaction amount.")
            continue
        transactions.append({"name": transaction_name, "amount": transaction_amount})
        
        another = input("Do you want to add another transaction? (y/n): ").strip().lower()
        if another != 'y':
            break

def show_discretionary_income(transactions):
    revenue = sum(t["amount"] for t in transactions if t["amount"] > 0)
    expenses = sum(-t["amount"] for t in transactions if t["amount"] < 0)
    discretionary_income = revenue - expenses
    print(f"Revenue: ${revenue:.2f} Expenses: ${expenses:.2f} Discretionary Income: ${discretionary_income:.2f}")

def main():
    transactions = []
    print("Welcome to my Finance App")

    while True:
        print("1. Calculate Net Pay")
        print("2. Enter Revenue or Expense")
        print("3. Show discretionary income")
        print("4. Exit")

        choice = input("Choice:  ").strip()
        if choice == '1':
            net_pay = calculate_gross_pay()
            transactions.append({"name": "net pay", "amount": net_pay})
        elif choice == '2':
            transaction(transactions)
        elif choice == '3':
            show_discretionary_income(transactions)
        elif choice == '4':
            print("Thanks for using My Finance App!")
            break
        else:
            print("Invalid choice. Please try again.\n")


if __name__ == "__main__":
    main()