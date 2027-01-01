def show_manu():
    print("\n==========SMART EXPANCE TRACKER===========\n")
    print("1.Add the Income")
    print("2.Add the Expence")
    print("3.View Balance")
    print("4.view the transaction history")
    print("5.exit")




transaction=[]
total_income=0
total_expance=0
def add_income():
    global total_income
    amount=float(input("enter the amount: "))
    if amount<0:
        print("invalid amount please enter positive amount")
        return
    source=input("enter the source of income: ")
    total_income+=amount
    transaction.append({'type':'income','amount':amount,'category':source})
    print("income added successufully")

def add_expence():
    global total_expance
    amount=float(input("entere the amount: "))
    if amount<0:
        print("enter the valid positive amount")
        return
    print("====EXPENSE CATEGORIES=====")
    print("1.food")
    print("2.shopping")
    print("3.travel")
    print("4.education")
    print("5.others")
    categories={
        "1":"food",
        "2":"shopping",
        "3":"travel",
        "4":"education",
        "5":'others'
    }
    choice=input("enter the choice: ")
    if choice not in categories:
        print("enter the valid choice")
        return
    total_expance+=amount
    transaction.append({
        'type':'amount',
        'amount':amount,
        'category':categories[choice]
    })
    print("enpense added successufully")

def balance():
    balance=total_income-total_expance
    print("======FINACIAL SUMMARY=====")
    print("total income: ",total_income)
    print("total expense: ",total_expance)
    print("available balance: ",balance)

def history():
    print("======TRANSACTION HISTORY======")
    if not transaction:
        print("no transaction available")
        return
    for index,val in enumerate(transaction,start=1):
        print("\nTransaction",index)
        print("type:",val['type'])
        print("amount:",val['amount'])
        print("category:",val["category1"])
print("this is the history of transaction")

while True:
    show_manu()
    choice=input("enter the choice: ")
    if choice=='1':
        add_income()
    elif choice=='2':
        add_expence()
    elif choice=='3':
        balance()
    elif choice=='4':
        history()
    elif choice=='5':
        print("thank you for using smart finance management system")
        break
    else:
        print("invalid choice")
              

    

