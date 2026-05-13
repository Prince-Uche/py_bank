import pybank

def main():
    transactions = []

    while True:
        print("--- PYBANK MENU ---")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Transaction Summary")
        print("5. Apply Compound Interest")
        print("6. Exit")

        choice = input("Enter choice (1-6): ")

        match choice:
            case "1":
                try:
                    amount = float(input("Enter deposit amount: "))
                    if amount <= 0:
                        print("Deposit must be positive.")
                    else:
                        transactions.append(["credit", amount])
                        print(f"Deposited {amount}")
                except ValueError:
                    print("Invalid amount.")

            case "2":
                summary = pybank.get_transaction_summary(transactions)
                try:
                    amount = float(input("Enter withdrawal amount: "))
                    if amount <= 0:
                        print("Withdrawal must be positive.")
                    if amount > summary[0][1]:
                        print("Withdrawal amount exceeds balance.")
                    else:
                        transactions.append(["debit", amount])
                        print(f"Withdrew {amount}")
                except ValueError:
                    print("Invalid amount.")

            case "3":
                summary = pybank.get_transaction_summary(transactions)
                net_balance = 0
                for label, value in summary:
                    if label == "net_balance":
                        net_balance = value
                        break
                print("Current Balance:", net_balance)

            case "4":
                summary = pybank.get_transaction_summary(transactions)
                print(summary)

            case "5":
                try:
                    balance = float(input("Enter starting balance: "))
                    rate = float(input("Enter annual rate (in decimal): "))
                    years = int(input("Enter number of years: "))
                    final_balance = pybank.compute_compound_interest(balance, rate, years)
                    print(f"Final balance after {years} years: {final_balance}")
                except ValueError:
                    print("Error")

            case "6":
                print("Exiting program. Goodbye!")
                break

            case _:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()