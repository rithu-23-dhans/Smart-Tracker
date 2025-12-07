from expense import Expense
from habit import Habit
import datetime
import random
import csv
import os

class Tracker:
    def __init__(self):
        self.expenses=[]
        self.habits=[]
        self.quotes=["Stay consistent!", "Every day counts.", "Small steps lead to big results!"]
        self.load_data()

    def show_motivation(self):
        print(random.choices(self.quotes),"\n")
    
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

    def view_summary(self):
        print("View summary")
        today=str(datetime.date.today())
        total=0
        for i in self.expenses:
            if i.date==today:
                total+=i.amount
        print("Total money spent today: ",total)
        
        if self.expenses:
            categories=[i.category for i in self.expenses]
            max_category=max(set(categories),key=categories.count)
            print("Most frequent expense category")
            print(max_category)
        else:
            print("No expenses found")

        if self.habits:
            done_count=sum(1 for i in self.habits if i.status=="done")
            total_count=len(self.habits)
            percentage=(done_count/total_count)*100
            print(f"Habit Completion Percentage: {percentage:.2f}")
        else:
            print("No habits found")

    def view_history(self):
        print('---Expenses History---')
        if self.expenses:
            print("| Date | Category | Amount |")
            for i in self.expenses:
                print(f"| {i.date} | {i.category} | {i.amount} |")
        else:
            print("No expenses found")
        
        print("---Habits History---")
        if self.habits:
            print("| Date | Habit | Status |")
            for i in self.habits:
                print(f"| {i.date} | {i.name} | {i.status} |")
        else:
            print("No habits found")

    def save_data(self):
        print("Saving data to expense.csv and habit.csv")

        try:
            with open("expense.csv","w",newline="") as f:
                w=csv.DictWriter(f,fieldnames=["Date","Category","Amount"])
                w.writeheader()
                for i in self.expenses:
                    w.writerow(i.expense_dict())

            with open("habit.csv","w",newline="") as f:
                w=csv.DictWriter(f,fieldnames=["Date","Habit","Status"])
                w.writeheader()
                for i in self.habits:
                    w.writerow(i.habit_dict())
            
            print("Successfully saved content to file")

        except Exception as e:
            print("Failed to write to expense.csv and habit.csv")

    def load_data(self):
        if os.path.exists("expense.csv"):
            with open("expense.csv","r") as f:
                r=csv.DictReader(f)
                for i in r:
                    self.expenses.append(Expense(i["Date"],i["Category"],i["Amount"]))
        if os.path.exists("habit.csv"):
            with open("habit.csv","r") as f:
                r=csv.DictReader(f)
                for i in r:
                    self.habit.append(Habit(i["Date"],i["Habit"],i["Status"]))
