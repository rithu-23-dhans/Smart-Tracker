from expense import Expense
from habit import Habit
import datetime

class Tracker:
    def __init__(self):
        self.expenses=[]
        self.habits=[]
        self.quotes=["Stay consistent!", "Every day counts.", "Small steps lead to big results!"]
        self.load_data()

    
    def add_expense(self):
        print("Add expense")
        date=input("Enter the date of expense(yyyy-mm-dd) or press enter for today:")
        if not date:
            date=str(datetime.date.today())
        
        category=input("Enter thec category of expense(Food, Travel, Shopping, etc.):")
        amount=float(input("Enter the amount of expense:"))
        exp=Expense(date,category,amount)
        self.expenses.append(exp)
        print("Expense added successfully")
    
    def add_habit(self):
        print("Add habit")
        date=input("Enter the date of habit(yyyy-mm-dd) or press enter for today:")
        if not date:
            date=str(datetime.date.today())
        
        name=input("Enter the name of the habit:")
        status=input("Enter the status of the habit(done/skipped):")
        hab=Habit(date,name,status)
        self.habits.append(hab)

    def 


        
        
