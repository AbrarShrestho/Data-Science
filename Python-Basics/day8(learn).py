# ## OOPS in Python
# class Student:
#     name = "Shrestho"

# s1 = Student()
# print(s1)
# print(s1.name)

# ####################
# class Car:
#     color = "Blue"
#     brand = "BMW"

# car1 = Car()
# print(car1.color)
# print(car1.brand)

## Construction ##
# class Students:
#     college_name = "ABC college"
#     name = "anonymous" # class attribute

#     def __init__(self, name, marks):
#         self.name = name # obj attr > class attr
#         self.marks = marks
#         print("adding new student in Database..")

# s1 = Students("Raiyan", 90)
# print(s1.name, s1.marks)
# print(Students.college_name)

# s2 = Students("Abrar", 95)
# print(s2.name, s2.marks)
# print(s2.college_name)
# print(s1.name)

## Method ##
# class Studnt:
#     college_name = "ABC College"

#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks

#     def welcome(self):
#         print("Welcome Student, ",self.name)

#     def get_marks(self):
#         return self.marks

# s1 = Studnt("Shrestho", 98)
# s1.welcome()
# print(s1.get_marks())

## Abstraction ##
class Car:
    def __init__(self):
        self.acc = False
        self.brk = False
        self.clutch = False

    def start(self):
        self.clutch = True
        self.acc = True
        print("Car started..")

car1 = Car()
car1.start()