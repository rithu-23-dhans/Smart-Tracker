class Expense:
    def __init__(self,date,category,amount):
        self.date=date
        self.category=category
        self.amount=amount
    def expense_dict(self):
        r={"Date":self.date,"Category":self.category,"Amount":self.amount}
        return r
if __name__=="__main__":
    o1=Expense("12-10-2025","Shopping",4500)
    print(o1.expense_dict())