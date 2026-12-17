# Assignment 1 - Bank ATM Console Application
# -------------------------------------------------------
# Build a Bank ATM Console Application in Python using operators, conditions, and loops only.
# Requirements:
# •	Display an ATM menu with options: Check Balance, Deposit Money, Withdraw Money, Exit
# •	Start with a default account balance.
# •	Allow the user to check their current balance.
# •	Allow the user to deposit money and update the balance.
# •	Allow the user to withdraw money only when sufficient balance is available.
# •	Display an appropriate message for insufficient balance.
# •	Use conditional statements to handle different ATM operations.
# •	Use a loop to keep displaying the ATM menu until the user chooses to exit.
# •	Use arithmetic and comparison operators for balance calculations and validations.
# •	Display appropriate messages after each transaction.

# ----------------------------------------------------------------------------------------

print("Welcome to XYZ bank ATM")

balance = 20000
while True:
    print("**ATM Menu**")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    option = int(input("Enter your option: "))

    if option == 1:
        print("Your current balance is : ", balance)
    elif option == 2:
        deposit = float(input("Enter the amount you need to deposit: "))
        if deposit > 0:
            balance = balance + deposit 
            print("Amount deposited successfully")
            print("Updated Balance is: ", balance)
        else:
            print("Please enter a valid amount")
    elif option == 3:
        withdraw = float(input("Enter the amount you need to withdraw: "))
        if withdraw > 0:
            if withdraw <= balance:
                balance = balance - withdraw
                print("Amount withdrawn successfully, please collect your cash")
                print("Remaining balance: ", balance)
            else:
                print("Insufficient balance")
        else:
            print("Please enter a valid amount")
    elif option == 4:
        print("Thank you for using XYZ bank ATM. Visit Again..")
        break
    else:
        print("Please select a valid option between 1 and 4")
             
    
    