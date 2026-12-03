## List and Tuple ##

#List
marks = [90, 78, 67, 94, 55]
print(marks)
print(type(marks))
print(marks[0])
print(marks[1])

student = ["Shrestho", 90, "Dhaka"]
print(student)

#Mutable
student[0] = "Abrar"
print(student)

#List Slicing
print(marks[1:4])
print(marks[1: ])
print(marks[-4 : -1])

#List Method
list = [2, 1, 3]
list.append(4)
print(list)

list.sort()
print(list)
print(list.sort())

list.sort(reverse=True) #Decending sort
print(list)

lists = ["banana", "apple", "litchi"]
print(lists.sort(reverse=True)) #sort hyeche but kichu return korbe na.
print(lists)
lists.reverse()
print(lists)

l1 = [3, 2, 5]
l1.insert(1, 10) #(index, value)
print(l1)
l1.pop(2)
print(l1)

#Tuple
tup = (2, 1, 3, 1)
print(type(tup))
tupl = () #empty tuple
print(tupl)
tup1 = (1, ) #single value er sthe (,) na dile tuple hisebe count hy na.je data dibo sei datatype hisebe count hy 
print(type(tup1))
print(tup[1:3])

#Tuple Method
t = (1, 2, 3, 4, 2, 2)
print(t.index(2)) #index(value),return korbe oi value er index
print(t.count(2))
