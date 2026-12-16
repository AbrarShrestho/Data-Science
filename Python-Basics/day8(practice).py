##  Create a Student class that takes name and marks of 3
# subjects as arguments in the constructor. Then create a
# method to print the average
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum +=val
        print(self.name,"your avg marks is : ",sum/3)


s1 = Student("Shrestho", [90, 95, 89])
s1.get_avg()        

s1.name = "Raiyan"
s1.get_avg()

## Create an Account class with 2 attributes: balance and
# account number. Create methods for debit, credit and printing
# the balance.
class Account:
    def __init__(self, bal, acc):
        self.bal = bal
        self.acc = acc

    #Debit method
    def debit(self,amount):
        self.bal -= amount
        print("bdt.",amount,"was debited.")
        print("total balance = ",self.get_bal)

    def credit(self, amount):
        self.bal += amount
        print("bdt.",amount, "was credited")
        print("total balance = ",self.get_bal)

    def get_bal(self):
        return self.bal


acc1 = Account(1000, 1234)
print(acc1.bal)
print(acc1.acc)
acc1.debit(100)
acc1.credit(500)
        