import random

accounts = {}

def CreAcc():
        
    name = str(input("Enter Your name : "))
    Ad = str(input("Address : "))
    PhoNo = str(input("Phone No : "))
    PanNo = input(("Pan Card number : "))

    accNo = random.randint(1000000000, 9999999999)
    while accNo in accounts:
        accNo = random.randint(1000000000, 9999999999)

    accounts[accNo] = {
            "Name": name,
            "Address": Ad,
            "Phone Number": PhoNo,
            "Pan Card Number": PanNo,
            "balance": 0
        }
    print(f"Your Account number is : {accNo}")
    print("You successfully created an account with us ..")
    print("Your current balance is : 0")
    

def DepMon():
    accNo = int(input("Enter your account number : "))
    if accNo not in accounts:
        print("Account number not found.\nPlease create an account first.")
        return
    amount = int(input("Enter the amount to deposit: "))
    accounts[accNo]["balance"] += amount

        
    print("Money deposited..")
    balance = accounts[accNo]["balance"]
    print(f"Your current balance is {balance}")
    
def witMoney():
        
    accNo = int(input("Enter your account number : "))
    if accNo not in accounts:
        print("Account number not found.\nPlease create an account first.")
        return
    amount = int(input("Enter the amount to withdraw: "))
    if  amount > accounts[accNo]["balance"]:
        print("Insufficient balance.")
        return
    accounts[accNo]["balance"]-= amount
    balance = accounts[accNo]["balance"]
    print(f"Money withdrawn: {amount}")
    print(f"Your current balance is: {balance}")

def seeDet():

    accNo = int(input("Enter your account number : "))
    if accNo not in accounts:
        print("Account number not found.\n Please create an account first.")
        return
    a = accounts[accNo]
    print(f"Name: {a['Name']}")
    print(f"Account Number: {accNo}")
    print(f"Balance: {a['balance']}")
    print(f"Phone Number: {a['Phone Number']}")
    print(f"Pan Card Number: {a['Pan Card Number']}")
    print(f"Address: {a['Address']}")

while True:
    
#MENU
    print("\n")
    print("Press (1,2,3,4,5 to access the following options) : ")
    print("1.Create Account ")
    print("2.Deposit Money")
    print("3.Withdraw Money")
    print("4.See Details")
    print("5.Exit")
    print("\n")

    Menu = int(input("Enter choice: "))  

    match Menu:
        case 1:
            CreAcc()
            
        case 2:
            DepMon()
            
        case 3:
            witMoney()
            
        case 4:
            seeDet()
            
        case 5:
            print("Thank you ..")
            break
            
        case _:
            print("Enter the valid choice >> (1,2,3,4,5)")