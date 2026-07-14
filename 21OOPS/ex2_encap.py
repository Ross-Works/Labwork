# Create a class BankAccount that has:
# 	attributes: owner, __balance (private attribute with default value 0).
# 	methods: deposit, withdraw, get_balance, transfer.
# 		deposit to add amount to balance if it's is +ve.
# 		withdraw to subtract amount from balance if it's +ve and less than balance.
# 		get_balance to display current balance.
# 		transfer to transfer amount from one account to another.

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance  

    def deposit(self, amount):
        if amount > 0:
            self.__balance = self.__balance + amount
            return f"Deposited {amount}. Your balance: {self.__balance}"
        else:
            return "Deposit amount must be positive."

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance =self.__balance- amount
            return f"Withdrew {amount}. Your balance: {self.__balance}"
        else:
            return "Invalid withdrawal amount."

    def get_balance(self):
        return f"Current balance: {self.__balance}"

    def transfer(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance =self.__balance - amount
            return f"{amount} transferred. Your balance: {self.__balance}"
        else:
            return "Invalid transfer amount."

acc1 = BankAccount("Roshan")

print(acc1.deposit(500))    
print(acc1.withdraw(200))    
print(acc1.get_balance())    
print(acc1.transfer(100))    
print(acc1.get_balance())   
