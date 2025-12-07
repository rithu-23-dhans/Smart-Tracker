class Habit:
    def __init__(self,date,name,status):
        self.date=date
        self.name=name
        self.status=status
    def habit_dict(self):
        r={"Date":self.date,"Habit":self.name,"Status":self.status}
        return r
if __name__=="__main__":
    o1=Habit("10-12-2025","Drawing","completed")
    print(o1.habit_dict())