from tracker import Tracker

track=Tracker()

while True:
    print("\nWelcome to Smart Tracker!\n")
    print("1. Add Expense")
    print("2. Add Habit")
    print("3. Exit")
    choice=input("Enter the choice to continue: ")
    if choice=="1":
        track.add_expense()
    elif choice=="2":
        track.add_habit()
    elif choice=="3":
        break
    else:
        print("Invalid option!Try again!!")