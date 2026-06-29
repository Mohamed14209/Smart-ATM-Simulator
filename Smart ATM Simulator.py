#    PIN
while True:
    try:
        pin = int(input("Enter the PIN: "))
        break
    except ValueError:
        print("Please enter valid numbers.")

password = 1420
balance = 5000

if pin != password:
    print("Incorrect PIN; the transaction was declined.")
    exit()

elif pin == password:
    print("Please select the operation:\n"
          "1) Withdraw\n"
          "2) Check Balance\n")

    while True:
        try:
            operation = int(input("Transaction Number: "))
            break
        except ValueError:
            print("Please enter valid numbers.")

    if operation == 1:
        amount = float(input("Enter the amount to withdraw: "))
        if amount > balance:
            print("Sorry, you have insufficient funds.")
        elif amount <= balance:
            balance = balance - amount
            print(f"Transaction successful. Your remaining balance is: {balance:.2f}")

    elif operation == 2:
        print(f"Current balance: {balance:.2f}")

    else:
        print("Invalid option.")