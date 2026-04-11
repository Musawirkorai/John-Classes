#loop
#functions
#list
#logic handling

expenses = []
def add_expense():
   name = input("Enter expense name : ")
   amount = float(input("Enter Amount : "))

   expense ={
      "name" : name,
      "amount": amount
   }

   expenses.append(expense)
   print("Expense aded Suncessfully")

def view_expense():
   if len (expenses) ==0:
      print("No expense Availibe")
      return


   print("All Expenses: ")
   for i , exp in enumerate(expenses , start = 1):
      print(f"{i} . {exp['name']} - ${exp['amount']:.2f}")
      print()
   
def total_expense():
   total = 0
   for exp in expenses:
      total +=exp["amount"]

   print(f"\nTotal Expenses: $ {total:.2f}\n")


def main():
   while True:
      print("====Expenses Tracker =======")
      print("1.Add Expense")
      print("2. View Expense")
      print("3. Show Total Expenses")
      print("4. Exit")


      choice = input("Enter your Choice : ")

      if choice == "1":
         add_expense()
      elif choice =="2":
         view_expense()
      elif choice =="3":
         total_expense()
      elif choice == "4":
         print("Exit the program ")
         break
      else:
         print("you have entred invalid input ")
         

      
main()
   
   


