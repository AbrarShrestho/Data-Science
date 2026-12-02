str1 = "This is a string"
str2 = 'Raiyan Abrar Shrestho'

str3 = "This is a string.\nWe are creating it in Python. "
print(str3)
str4 = "This is a string.\tWe are creating it in Python. "
print(str4)

s1 = "Raiyan"
s2 = " Abrar"
s3 = s1 + s2
print(s3)
print(len(s3))

ch = s1[0]
print(ch)
print(s1[3])

##################################
#Scling
str = "Hello World"
print(str[1:6])
print(str[ : 8])
print(str[3: ])

st = "Apple"
print(st[-3 : -1])

##################################
#String Function
st1 = "i am am Studing Python from Youtube."
print(st1.endswith("be."))
print(st1.capitalize())
print(st1)
stt = st1.capitalize()
print(stt)

print(st1.replace("Python" , "Java"))
print(st1.find("S")) #return 1st index of 1st occurrence
print(st1.count("am"))

##################################
#Conditional Statements
age = 16
if(age >= 18): #if(True):
    print("can vote and apply")
    print("can drive")

light = "pink"
if(light == "red"):
    print("stop")
elif(light == "green"):
    print("go")
elif(light == "yellow"):
    print("look")
else:
    print("Light is broken")
print("End of code")

##########################
marks = int(input("ENter student Marks : "))

if(marks >= 90):
    grade = "A"
elif(marks >= 80 and marks < 90):
    grade = "B"
elif(marks >= 70 and marks <80):
    grade = "C"
else:
    grade = "D"
print("Grade of the student : ",grade)

###########################
#Nesting 
age = int(input("ENter Age : "))

if(age >= 18):
    if(age >= 80):
       print("Cant drive")
    else:
        print("Can drive")
else:
    print("cannot drive")

