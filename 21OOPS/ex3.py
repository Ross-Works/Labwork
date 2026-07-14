# Create two accounts account_1 with owner Rabindra and account_2 with owner John.
# 	Deposit 1000 to account_1 and 500 to account_2.
# 	Withdraw 200 from account_1 and 100 from account_2.
# 	Transfer 200 from account_1 to account_2.

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance  

    def deposit(self, amount):
        if amount > 0:
            self.__balance = self.__balance + amount   
            return f"{self.owner} deposited {amount}. Balance: {self.__balance}"
        else:
            return "Deposit amount must be positive."

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance = self.__balance - amount   
            return f"{self.owner} withdrew {amount}. Balance: {self.__balance}"
        else:
            return "Invalid withdrawal amount."

    def get_balance(self):
        return f"{self.owner}'s balance: {self.__balance}"

    def transfer(self, amount, other_account):
        if amount > 0 and amount <= self.__balance:
            self.__balance = self.__balance - amount  
            other_account.__balance = other_account.__balance + amount  
            return f"{self.owner} transferred {amount} to {other_account.owner}. Balance: {self.__balance}"
        else:
            return "Invalid transfer amount."


account_1 = BankAccount("Rabindra")
account_2 = BankAccount("John")

print(account_1.deposit(1000))
print(account_2.deposit(500))   

print(account_1.withdraw(200))  
print(account_2.withdraw(100)) 


print(account_1.transfer(200, account_2))   

print(account_1.get_balance())
print(account_2.get_balance())
