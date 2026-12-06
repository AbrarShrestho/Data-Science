# #Print num from 1 to 100
# i = 1
# while i <= 100:
#     print (i)
#     i += 1
# print("End")

# #Print numbers from 100 to 1.
# i = 100
# while i >= 1:
#     print(i)
#     i -= 1

# #Print the multiplication table of a number n.
# n = int(input("Enter N : "))
# i = 1
# while i <= 10:
#     print (n," * ",i ,":", n*i)
#     i += 1

#Print the elements of the following list using a loop
# nums = [1, 4, 9, 16, 25, 36, 49,64, 81, 100]
# idx = 0
# while idx < len(nums):
#     print(nums[idx])
#     idx +=1

# # Search for a number x in this tuple using a loop.
# num = (1, 4, 9, 16, 25, 36, 49,64, 81, 100)
# x = int(input("Enter X : "))
# i = 0
# while i < len(num):
#      if(num[i] == x):
#           print ("FOUND at idx", i)
#           break
#      i += 1

# #print odd number:
# i = 1
# while i <= 10:
#      if(i%2 == 0):
#           i += 1
#           continue
#      print(i)
#      i += 1

 
##Using For loop:
# Print the elements of the following list using a loop
# nums = [1, 4, 9, 16, 25,36, 49,64, 81, 100]

# for i in nums:
#      print(i)

# #Search for a number x in this tuple using a loop.
# nums = (1, 4, 9, 16, 25,36, 49,64, 81, 100, 81)
# x =int(input("Enter X : "))

# idx = 0
# for i in nums:
#      if(i == x):
#            print("number found at idx:",idx)
#      idx += 1

##Print even number :
# for i in range (2,100,2):
#      print(i)

## using for & range ()
#print number from 1 to 100
# for i in range (1,101):
#     print(i)

# #print number 100 to 1:
# for i in range(100, 0, -1):
#     print(i)

#print the multiplication table of a number n:
# n = int (input("Enter n: "))
# for i in range (1, 11):
#     print(n*i)

# Find the sum of the first n numbers (using while)
# n = int(input("Enter N: "))
# sum = 0
# for i in range(1, n+1):
#     sum +=i
# print("Sum is : ",sum)   

# n = int(input("Enter N: "))
# i = 1
# sum = 0
# while i <= n:
#     sum += i
#     i += 1

# print("sum = ",sum)

# Find the factorial of n (using for)
n = int(input("Enter n : "))
fact = 1
i = 1
while i <= n:
    fact *= i
    i += 1
print("factorial : ",fact)

