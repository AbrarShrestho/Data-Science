print("Hello World!")
print("My name is Shrestho.","I studied in CSE")
print(23)
print(10+20)

#####################################

name = "Shrestho"
age = 25
price = 20.44
age2 = age

print(name)
print(age)
print(price)
print("My name is : ",name)
print("My age is : ",age)
print(age2)

print(type(name))
print(type(age))
print(type(price))

age = 23
old = False
a = None
print(type(old))
print(type(a))

###########################################
#print SUM
a = 2
b = 3
sum = a+b
print(sum)

#Arithmetic Operator
a = 5
b = 3
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b)
print(a**b)

#relational operator

a = 50
b = 20

print(a==b) #false
print(a != b) #true
print(a >= b) #true
print ( a <= b) #false

#Assignment Operator
num = 10
#num = num + 10
num += 10
num -= 10
print( "Num :",num)

#Logical Operator
print(not False)
print(not True)
a = 50
b = 20
print(not(a>b))
val1 = False
val2 = True
print("And Operator : ", val1 and val2)

print ("OR operator :", val1 or val2)

print("OR operator : ", (a == b) or (a > b))

#Type conversion

a = 2
b = 4.25
c = int("2")

sum = a + b
print(sum)
print (b + c)

#input
input("Enter your name : ")
age = int(input("Enter your age : "))
print("You entered ", age)
print(type(age),age)

###################################
name = input("Enter name: ")
age = int (input("Enter age : "))
marks = float(input("ENter marks: "))

print("Welcome", name)
print("Age : ",age)
print("Marks : ",marks)
