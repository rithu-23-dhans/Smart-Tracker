from tracker import Tracker

track=Tracker()

while True:
    print("\nWelcome to Smart Tracker!\n")
    print("1. Add Expense")
    print("2. Add Habit")
    print("3. View Summary")
    print("4. View History")
    print("5. Save and Exit")
    choice=input("Enter the choice to continue: ")
    if choice=="1":
        track.add_expense()
    elif choice=="2":
        track.add_habit()
    elif choice=="3":
        track.view_summary()
    elif choice=="4":
        track.view_history()
    elif choice=="5":
        track.save_data()
        break
    else:
        print("Invalid option!Try again!!")

print([i.expense_dict() for i in track.expenses])
print([i.habit_dict() for i in track.habits])