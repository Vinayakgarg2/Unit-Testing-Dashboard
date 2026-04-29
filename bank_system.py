class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            return "Invalid deposit"
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount > self.balance:
            return "Insufficient funds"
        self.balance -= amount
        return self.balance

    def transfer(self, other_account, amount):
        if self.withdraw(amount) == "Insufficient funds":
            return "Transfer failed"
        other_account.deposit(amount)
        return "Transfer successful"