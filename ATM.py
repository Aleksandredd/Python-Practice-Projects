import os

file_name = "balance.txt"

if not os.path.exists(file_name):
    with open(file_name, "w") as file:
        file.write("1000")


def get_balance():
    with open(file_name, "r") as file:
        return float(file.read())


def save_balance(balance):
    with open(file_name, "w") as file:
        file.write(str(balance))


while True:

    print("\n===== ATM =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Current Balance:", get_balance())

    elif choice == "2":
        try:
            amount = float(input("Enter deposit amount: "))

            if amount <= 0:
                print("Amount must be positive.")
            else:
                balance = get_balance()
                balance += amount
                save_balance(balance)
                print("Deposit successful.")
                print("New Balance:", balance)

        except ValueError:
            print("Invalid amount!")

    elif choice == "3":
        try:
            amount = float(input("Enter withdrawal amount: "))
            balance = get_balance()

            if amount <= 0:
                print("Amount must be positive.")

            elif amount > balance:
                print("Insufficient balance.")

            else:
                balance -= amount
                save_balance(balance)
                print("Withdrawal successful.")
                print("New Balance:", balance)

        except ValueError:
            print("Invalid amount!")

    elif choice == "4":
        print("Thank you for using our ATM.")
        break

    else:
        print("Invalid choice!")