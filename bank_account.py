class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
    
    def get_balance(self):
        return self.balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit harus lebih dari 0")
        self.balance += amount
        return f"Sisa saldo anda sebesar {self.balance}"
        
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Penarikan dana harus lebih dari 0")
        if amount > self.balance:
            raise ValueError("Saldo anda kurang")
        self.balance -= amount
        return f"Sisa saldo anda sebesar {self.balance}"

class SavingsAccount(BankAccount):
    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate
    
    def add_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        return f"Bunga ditambahkan sebesar {interest}, saldo sekarang {self.balance}"


rekeningku = SavingsAccount("Nur Cholis", 200000, 0.05)

print(rekeningku.get_balance())
print(rekeningku.add_interest())
print(rekeningku.get_balance())

print(SavingsAccount.__mro__)

        
