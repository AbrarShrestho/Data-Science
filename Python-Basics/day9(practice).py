## Define a circle class to create a circle with radius r using the constructor.define an Area() method of the class which calculate the area od the circle.
# define a parameter() method of the class which allows you to calculate the perimeter of the circle.

# class Circle:
#     def __init__(self, radius):
#         self.radius = radius

#     def area(self):
#         return 3.1416 * self.radius ** 2

#     def perimeter(self):
#         return 2 * 3.1416 * self.radius

    
# c1 = Circle(21)
# print(c1.area())
# print(c1.perimeter())
        
## Define an Employee class with attributes role, department and salary.this class also has the showDetails() method.
# class Employee:
#     def __init__(self,role, dept, salary):
#         self.role = role
#         self.dept = dept
#         self.salary = salary

#     def showDetails(self):
#         print("role = ",self.role)
#         print("dept = ",self.dept)
#         print("salary = ", self.salary)

# e1 = Employee("HR", "Account", "50,000")
# e1.showDetails()
        
# ## create an Engineer class that inherits properties from Employee and has additional attribute : name and age.
# class Engineer(Employee):
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#         super().__init__("Engineer", "IT", "75,000")

# eng1 = Engineer("Elon Musk", 55)
# eng1.showDetails()

## Create a class called Order which stores item & its price.
# use dunder function __gt__() to convey that:
# order1 > order2 if price of order1 > price of order2

class Order:
    def __init__(self, item, price ):
        self.item = item
        self.price = price

    def __gt__(self, odr2):
        return self.price > odr2.price
        

odr1 = Order("chips", 20)
odr2 = Order("tea", 15)
print(odr1 > odr2)