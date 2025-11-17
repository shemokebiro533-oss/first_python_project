class BankAccount:
    def __init__(self, name, balance):
        self.owner = owner
        self.balance = balance
    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if self.balance>=amount:
            self.balance -= amount
        else:
            print("insufficient balance")

    def get_balance(self):
        return self.balance
#object
account=BankAccount("cherono", 250)
account.deposit(100)
account.withdraw(500)
print("Balance: ", account.get_balance())

