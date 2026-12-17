def show_balance():
    print(f"Your available balance is : {balance} rs")

def deposit():
    amount=float(input("Enter deposit amount : "))
    if(amount<=0):
        print("Error !")
    else:
        return amount

def withdraw():
    w=float(input("Enter an amount : "))

    if w>balance:
        print("INSUFFICIANT BALANCE")
    else:
        return w

def loan(balance):
        print("You need to have atleast 5% Of the loan ammount ")
        loan=float(input("Enter your loan amount : "))
        if(balance>=(loan*5)/100):
            print("Your loan ammount is succesfully sactioned!\n Annual interest rate is 8%.......")
            return loan
            
        else:
            print("You have less than 5% Of the amount! \n we cannot sanction your loan......")
        
def exit():
    exit

balance=0
is_running = True

while is_running :
    print("....................")
    print("Banking program")
    print("....................")
    print("1.Show balance")
    print("2.Deposit")
    print("3.Withdraw")
    print("4.Exit")
    print("5.Loan")

    choice = input("Enter your choice (1-5) : ")
    
    if choice == '1':
        show_balance()
    
    elif choice == '2':
        balance+=deposit()
        show_balance()
    
    elif choice == '3':
        balance-=withdraw()
        show_balance()
    
    elif choice == '5':
        balance+=loan(balance)
        
    elif choice == '4':
        exit()
    else:
        print ("Choose a correct option !")
    print("Thanks for choosing XYZ Bank.\nHave a nice day!")
    print("....................")