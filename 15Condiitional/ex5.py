# Store customer balance in a variable. Ask user for amount to withdraw. If desired amount is less than total balance display, 123 withdrawn successfully. New Balance: 456 else display Insufficient balance. You only have 123 in your account
balance = 123
withdraw_amt = int(input("Enter amount: "))

if withdraw_amt > 0:
    if withdraw_amt<balance:
        balance = balance - withdraw_amt
        print(f"{withdraw_amt} withdrawn successfully. New Balance: {balance}")
    elif withdraw_amt == balance:
        print("Full withdrawal not allowed. Please enter a smaller amount.")
    else:
        print(f"Insufficient balance. You only have {balance} in your account")
else:
        print("Invalid amount. Withdrawal must be greater than 0")

