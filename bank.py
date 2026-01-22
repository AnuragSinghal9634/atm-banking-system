from account import Account

class Bank:
    def __init__(self, data_file):
        self.data_file = data_file
        self.accounts = {}
        self.load_accounts()

    def load_accounts(self):
        try:
            with open(self.data_file, "r") as file:
                for line in file:
                    acc_no, name, pin, balance = line.strip().split(",")
                    self.accounts[acc_no] = Account(
                        acc_no, name, pin, float(balance)
                    )
        except FileNotFoundError:
            open(self.data_file, "w").close()

    def save_accounts(self):
        with open(self.data_file, "w") as file:
            for acc in self.accounts.values():
                file.write(
                    f"{acc.account_number},{acc.name},{acc.pin},{acc.balance}\n"
                )

    def create_account(self, acc_no, name, pin):
        if acc_no in self.accounts:
            print("Account already exists.")
            return
        self.accounts[acc_no] = Account(acc_no, name, pin)
        self.save_accounts()
        print("Account created successfully.")

    def authenticate(self, acc_no, pin):
        account = self.accounts.get(acc_no)
        if account and account.verify_pin(pin):
            return account
        return None
