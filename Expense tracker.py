# EXPENSE TRACKER MINI PROJECT 1.

Expense=[]
print("WELCOME TO THE EXPENSE TRACKER")
while True:
  print("==========MENU=========")
  print("1.Add Expense")
  print("2.View all Expenses")
  print("3.Display Total Amount")
  print("4.Exit")

  choice=int(input("Enter the choice:-"))
#if choice =1
  if(choice==1):
    Date=input("Enter the date of expenses:-")
    Category=input("Enter the category of expense:-")
    Description=input("Enter the Description about the expense:-")
    Amount=float(input("Enter the amount of expense:-"))
    expenses={    "Date":Date,"Category":Category,"Description":Description,"Amount":Amount}

    Expense.append(expenses)
    print("Expense added successfully ")

#if choice=2
  elif(choice==2):
    if(len(Expense)==0):
      print("No expense added")
    else:
      count=1
      for items in Expense:
        print(f"\nEXPENSE NUMBER  {count}. {items["Date"]},{items["Category"]},{items["Description"]},{items["Amount"]}")
        count=count+1

# choice =3
  elif(choice==3):
     total=0
     for items in Expense:
       total=total+items["Amount"]
     print("\n TOTAL AMOUNT->",total)

# choice =4
  elif(choice==4):
       print("THANK YOU FOR USING OUR SYSTEM")
       break
  else:
    print("Invalid choice!!")
