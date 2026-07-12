class BankAccount:
    def __init__(self, opening_balance):
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self.balance = opening_balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be greater than zero.")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdraw must be greater than zero")
        
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        
        if amount <= self.balance:
            self.balance -= amount
        
        

 