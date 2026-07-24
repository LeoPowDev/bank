class Account:
    # Base account with shared behaviour
    def __init__(self, name, balance, min_balance):
        self.name = name
        self.balance = balance
        self.min_balance = min_balance

    def deposit(self, amount):
        if amount <= 0:   # block invalid deposits
            print("Deposit amount must be positive.")
            return
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:   # block invalid withdrawals
            print("Withdrawal amount must be positive.")
            return

        if self.balance - amount >= self.min_balance:  # check limit
            self.balance -= amount
        else:
            print("Sorry, not enough funds!")

    def statement(self):
        print(f"Account Balance: ${self.balance}.")


class Current(Account):
    # Allows overdraft to -1000
    def __init__(self, name, balance):
        super().__init__(name, balance, min_balance=-1000)

    def __str__(self):
        return f"{self.name}'s Current Account : Balance ${self.balance}"


class Saving(Account):
    # Cannot go below 0
    def __init__(self, name, balance):
        super().__init__(name, balance, min_balance=0)

    def __str__(self):
        return f"{self.name}'s Savings Account : Balance ${self.balance}"


print("Welcome to Python Bank!")

name = input("Enter your name: ").strip().title()

# Validate account type
while True:
    acc_type = input("Current or Saving account? ").lower().strip()
    if acc_type in ["current", "saving"]:
        break
    print("Invalid choice, try again.")

# Validate starting balance
while True:
    try:
        balance = float(input("Enter your starting balance: "))
        break
    except ValueError:
        print("Please enter a valid number.")

# Create chosen account
account = Current(name, balance) if acc_type == "current" else Saving(name, balance)

print("\nAccount created successfully!")
print(account)

# Main menu
while True:
    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. View Statement")
    print("4. Exit")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        amount = float(input("Enter amount to deposit: "))
        account.deposit(amount)
        print("Deposit successful.")

    elif choice == "2":
        amount = float(input("Enter amount to withdraw: "))
        account.withdraw(amount)
        print("Withdrawal complete.")

    elif choice == "3":
        account.statement()

    elif choice == "4":
        print("Exit.")
        break

    else:
        print("Invalid option, try again.")

