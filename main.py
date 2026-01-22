from bank import Bank

DATA_FILE = "data/accounts.txt"
bank = Bank(DATA_FILE)

def main_menu():
    print("\n--- Welcome to ATM ---")
    print("1. Create Account")
    print("2. Login")
    print("3. Exit")

def user_menu():
    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Logout")

while True:
    main_menu()
    choice = input("Enter choice: ")

    if choice == "1":
        acc_no = input("Enter new account number: ")
        name = input("Enter name: ")
        pin = input("Set 4-digit PIN: ")
        bank.create_account(acc_no, name, pin)

    elif choice == "2":
        acc_no = input("Enter account number: ")
        pin = input("Enter PIN: ")
        account = bank.authenticate(acc_no, pin)

        if account:
            print(f"\nWelcome {account.name}!")
            while True:
                user_menu()
                user_choice = input("Choose option: ")

                if user_choice == "1":
                    amount = float(input("Enter deposit amount: "))
                    account.deposit(amount)
                    bank.save_accounts()

                elif user_choice == "2":
                    amount = float(input("Enter withdrawal amount: "))
                    account.withdraw(amount)
                    bank.save_accounts()

                elif user_choice == "3":
                    account.check_balance()

                elif user_choice == "4":
                    print("Logged out.")
                    break

                else:
                    print("Invalid option.")
        else:
            print("Invalid account number or PIN.")

    elif choice == "3":
        print("Thank you for using ATM.")
        break

    else:
        print("Invalid choice.")
