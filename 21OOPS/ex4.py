# Create two accounts account_1 with owner Rabindra and account_2 with owner John.
# 	Deposit 1000 to account_1 and 500 to account_2.
# 	Withdraw 200 from account_1 and 100 from account_2.
# 	Transfer 200 from account_1 to account_2.

class BankAccount:
    def __init__(self, owner):
        self.owner = owner
        self.__balance = 0

    def deposit(self, amount):
        self.__balance = self.__balance + amount
        print(f"{amount} deposited to {self.owner}")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient balance")
        else:
            self.__balance = self.__balance - amount
            print(f"{amount} withdrawn from {self.owner}")

    def transfer(self, amount, account):
        if amount > self.__balance:
            print("Insufficient balance")
        else:
            self.__balance = self.__balance - amount
            account.__balance = account.__balance + amount
            print(f"{amount} transferred from {self.owner} to {account.owner}")

    def get_balance(self):
        print(f"{self.owner}'s Balance: {self.__balance}")


account_1 = BankAccount("Raj")
account_2 = BankAccount("John")

account_1.deposit(1000)
account_2.deposit(500)

account_1.withdraw(200)
account_2.withdraw(100)

account_1.transfer(200, account_2)

account_1.get_balance()
account_2.get_balance()