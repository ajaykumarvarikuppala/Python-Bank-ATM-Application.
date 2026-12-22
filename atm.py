# Python Bank ATM Application
# Beginner project demonstrating basic Object-Oriented Programming.

class Bank:
    def __init__(self, name, account_number, branch, ifsc, balance):
        self.name = name
        self.account_number = account_number
        self.branch = branch
        self.ifsc = ifsc
        self.balance = balance

    def withdraw(self):
        try:
            amount = float(input("Enter withdrawal amount: ₹"))

            if amount <= 0:
                print("Please enter an amount greater than zero.")
            elif amount > self.balance:
                print("Insufficient balance.")
            else:
                self.balance -= amount
                print("Please collect your cash.")
                print(f"Available balance: ₹{self.balance:.2f}")

        except ValueError:
            print("Please enter a valid number.")

    def deposit(self):
        try:
            amount = float(input("Enter deposit amount: ₹"))

            if amount <= 0:
                print("Please enter an amount greater than zero.")
            else:
                self.balance += amount
                print("Amount deposited successfully.")
                print(f"Available balance: ₹{self.balance:.2f}")

        except ValueError:
            print("Please enter a valid number.")

    def check_balance(self):
        print(f"Current available balance: ₹{self.balance:.2f}")


def main():
    # Use sample details only. Do not add real banking information.
    account = Bank(
        name="Sample User",
        account_number="1234567890",
        branch="Hyderabad",
        ifsc="SAMPLE000123",
        balance=600000
    )

    while True:
        print("\n===== Welcome to ATM =====")
        print("1. Withdraw")
        print("2. Deposit")
        print("3. Check Balance")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            account.withdraw()
        elif choice == "2":
            account.deposit()
        elif choice == "3":
            account.check_balance()
        elif choice == "4":
            print("Thank you for using our ATM.")
            break
        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
