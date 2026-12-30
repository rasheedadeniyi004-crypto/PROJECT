<<<<<<< HEAD
#  A TRACTER THAT TRACES YOUR EXPENSES

expenses = []
category_totals = {}
print("=" * 50)  
print("   A TRACKER THAT TRACKS YOUR EXPENSES")
print("=" * 50)
name = input("Enter name to start: ")
print(f"Welcome {name}!")

print("=" * 50)

salary = int(input("Enter monthly salary: "))
balance = salary

while True:  # A while true loop that dring back the question...
    print("\n1.Add expenses")
    print("2. Add income")
    print("3.  View balance")
    print("4. Summary by category")
    print("5. Exit")

    try: # a try function checks if there error
        # adding a if & elif conditions
        choose = int(input("Enter choice (1-5): "))

        if choose == 1:
            date =input("Date (YYYY-MM-DD) : ")
            category = input("Category (transport/food/data/rent/other): ")
            amount=int(input(f"Enter amount of {category} : "))
            if amount < 0 :
                print("Error: amount must be a positive number. Please try again. ")
                while amount < 0 :
                    amount=int(input(f"Enter amount of {category} : "))
                    
            description = input("Description : ")
            salary -= amount
            print(f"Extenses saved. current balance : (NGN){salary}")

            expenses.append({
                "date": date,
                "category": category,
                "amount": amount,
                "description": description
            })

            category_totals[category] = (
                category_totals.get(category, 0) + amount
            )


            

        elif choose == 2:
            income= int(input("Add income : "))
            salary += income
            print(f"current balance : N{salary}")
      

        elif choose== 3:
            print("Current Bal : N",salary)

        elif choose == 4:
            print("=============== Summary By Category ================")
            if not category : 
                print(' No category added yet')
            for category, total in category_totals.items():
                print(f"{category} : N{total}".upper())
            print("="*50)
            

        elif choose == 5:
            print("Final balance:", balance)
            print(f"\n '|> Hello.! mr/mrs {name} you currently have N{salary} in your account")
            break # the loop break when the condition is true

        else:
            print("Invalid choice")
            continue # the loop conditnue....that is the loop strt from the bigining again


    except ValueError: # A except that print when theres an error

        print("Please enter a valid whole number.")
=======
#  A TRACTER THAT TRACES YOUR EXPENSES

expenses = []
category_totals = {}
print("=" * 50)  
print("   A TRACKER THAT TRACKS YOUR EXPENSES")
print("=" * 50)
name = input("Enter name to start: ")
print(f"Welcome {name}!")

print("=" * 50)

salary = int(input("Enter monthly salary: "))
balance = salary

while True:  # A while true loop that dring back the question...
    print("\n1.Add expenses")
    print("2. Add income")
    print("3.  View balance")
    print("4. Summary by category")
    print("5. Exit")

    try: # a try function checks if there error
        # adding a if & elif conditions
        choose = int(input("Enter choice (1-5): "))

        if choose == 1:
            date =input("Date (YYYY-MM-DD) : ")
            category = input("Category (transport/food/data/rent/other): ")
            amount=int(input(f"Enter amount of {category} : "))
            if amount < 0 :
                print("Error: amount must be a positive number. Please try again. ")
                while amount < 0 :
                    amount=int(input(f"Enter amount of {category} : "))
                    
            description = input("Description : ")
            salary -= amount
            print(f"Extenses saved. current balance : (NGN){salary}")

            expenses.append({
                "date": date,
                "category": category,
                "amount": amount,
                "description": description
            })

            category_totals[category] = (
                category_totals.get(category, 0) + amount
            )


            

        elif choose == 2:
            income= int(input("Add income : "))
            salary += income
            print(f"current balance : N{salary}")
      

        elif choose== 3:
            print("Current Bal : N",salary)

        elif choose == 4:
            print("=============== Summary By Category ================")
            if not category : 
                print(' No category added yet')
            for category, total in category_totals.items():
                print(f"{category} : N{total}".upper())
            print("="*50)
            

        elif choose == 5:
            print("Final balance:", balance)
            print(f"\n '|> Hello.! mr/mrs {name} you currently have N{salary} in your account")
            break # the loop break when the condition is true

        else:
            print("Invalid choice")
            continue # the loop conditnue....that is the loop strt from the bigining again


    except ValueError: # A except that print when theres an error

        print("Please enter a valid whole number.")
>>>>>>> 4577c02a47606d49471f72c520acf6a898165ada
print("hello world !")