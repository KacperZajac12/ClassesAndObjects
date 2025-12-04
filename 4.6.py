class BankAccount:
    def __init__(self, account_no):
        self.acount_no = account_no
        self.funds = 0.00

    def deposit_funds(self, number):
        self.funds += number
        print(f"Deposited: {number} PLN")

    def withdraw_funds(self, number):
        if number > self.funds:
            print("Insufficient funds on the account!")
        else:
            self.funds -= number

    def display_funds(self):
        print(f"Balance: {self.funds}.")


moje_konto = BankAccount("11 1111 1111 1111 1111 1111 1111")

moje_konto.display_funds()
moje_konto.deposit_funds(25.30)
moje_konto.display_funds()
moje_konto.withdraw_funds(31.70)
moje_konto.display_funds()
moje_konto.withdraw_funds(14)
moje_konto.display_funds()
