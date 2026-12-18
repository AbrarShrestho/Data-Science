## OOPs ##
# del #
# class Student:
#     def __init__(self, name):
#         self.name = name

# s1 = Student("Shrestho")

# print(s1.name)
# del s1.name
# print(s1.name)

############################
# class Account:
#     def __init__(self, acc_no, acc_pass):
#         self.acc_no = acc_no
#         self.acc_pass = acc_pass

#     def reset_pass(self):
#         print(self.acc_pass)

# acc1 = Account("12345", "abcd")

# print(acc1.acc_no)
# print(acc1.reset_pass())
        
###############################
# class Person:
#     __name = "Anonymous"

#     def __hello(self):
#         print("hello person!")

#     def welcome(self):
#         self.__hello()

# p1 = Person()
# print(p1.welcome())

###############################
## Inheritance ##
# class Car:
#     color = "black"
#     @staticmethod
#     def start():
#         print("car started..")

#     @staticmethod
#     def stop():
#         print("Car stoped.")

# class ToyotaCar(Car):
#     def __init__(self, name):
#         self.name = name

# car1 = ToyotaCar("fortuner")
# car2 = ToyotaCar("prius")

# print(car1.start())

## Multi-level inheritance ##
# class Car:
#     @staticmethod
#     def start():
#         print("Car stated..")

#     @staticmethod
#     def stop():
#         print("Car stopped.")

# class ToyotaCar(Car):
#     def __init__(self, brand):
#         self.brand = brand

# class Fortuner(ToyotaCar):
#     def __init__(self, type):
#         self.type = type

# car1 = Fortuner("diesel")
# car1.start()
        
        
## Multiple inheritance ##
# class A:
#     varA = "welcome to class A."

# class B:
#     varB = "welcome to class B."

# class C(A, B):
#     varC = "welcome to class C."

# c1 = C()
# print(c1.varA)
# print(c1.varC)
# print(c1.varB)

        
## Super Method ##
# class Car:
#     def __init__(self, type):
#         self.type = type

#     @staticmethod
#     def start():
#         print("car started..")

#     @staticmethod
#     def stop():
#         print("car stopped.")

# class ToyotaCar(Car):
#     def __init__(self, name, type):
#         super().__init__(type)
#         self.name = name
#         super().start()

# car1 = ToyotaCar("prius", "electric")
# print(car1.type)
# print(car1.name)
        
## class Method ##
# class Person:
#     name = "anonymous"

#     @classmethod
#     def ChangeName(cls, name):
#         cls.name = name

# p1 = Person()
# p1.ChangeName("Raiyan")
# print(p1.name)
# print(Person.name)

## property Decorator ##
# class Student:
#     def __init__(self, phy, chem, math):
#         self.phy = phy
#         self.chem = chem
#         self.math = math

#     @property
#     def percentage(self):
#         return str((self.phy + self.chem + self.math) / 3) + "%"

# stu1 = Student(90, 98, 89)
# print(stu1.percentage)

# stu1.phy = 99
# print(stu1.percentage)        

## Polymorphism ##
# class Complex:
#     def __init__(self, real, img):
#         self.real = real
#         self.img = img

#     def showNumber(self):
#         print(self.real, "i + ", self.img, "j")

#     def add(self, num2):
#         newReal = self.real + num2.real
#         newImg = self.img + num2.img
#         return Complex(newReal,newImg)

# num1 = Complex(1, 3)
# num1.showNumber()

# num2 = Complex(4, 5)
# num2.showNumber()

# num3 = num1.add(num2)
# num3.showNumber()

## Using Dunder Function ##
class Complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def showNum(self):
        print(self.real, "i + ", self.img, " j ")

    def __add__(self, num2):
        newReal = self.real + num2.real
        newImg = self.img + num2.img
        return Complex(newReal, newImg)

num1 = Complex(1, 3)
num1.showNum()

num2 = Complex(4, 5)
num2.showNum()

num3 = num1 + num2
num3.showNum()
        
        
        