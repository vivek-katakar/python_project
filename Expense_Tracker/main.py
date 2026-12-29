def show_manu():
    print("\n==========SMART EXPANCE TRACKER===========\n")
    print("1.Add the Income")
    print("2.Add the Expence")
    print("3.View Balance")
    print("4.Exit")
balance=0
while True:
    choice=input("enter the choice: ")
    if choice=='1':
        amount=float(input("enter the income amount: "))
        balance+=amount
        print("income amount added succesfully")
        print("total balance available: ",balance)
    elif choice=='2':
        amount=float(input("enter the expence amount: "))
        if balance>=amount:
            balance-=amount
            print("expence added successfully")
        else:
            print("insufficient balance")
        print("total available balance: ",balance)
    elif choice=='3':
        print("current balance ",balance)
    elif choice=='4':
        print("thank you for using expance tracker")
        break
    else:
        print("invalid choice,try again")

