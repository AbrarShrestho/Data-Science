# ## Loops ##
# #While loop:
# count = 1
# while count <=5:
#     print("Shrestho")
#     count +=1
# print (count)

# #print num from 1 to 5:
# i = 1
# while i <= 5:
#     print(i)
#     i +=1
# print("loop ended")

# i = 5
# while i >= 1:
#     print(i)
#     i -= 1

# #Break & Continue
# i = 0
# while i <= 5:
#     if(i == 3):
#         i += 1
#         continue
#     print(i)
#     i += 1

## For Loop
# name = ["raiyan", "shrestho", "tithi", "abrar"]
# for val in name:
#     print(val)

# #Using tuple
# tup = (1,2,4 ,6,3,9)

# for i in tup:
#     print(i)

# str = "Raiyan ABrar"
# for char in str:
#     print(char)

# for char in str:
#     if(char == 'A'):
#         print("A found")
#         break
#     print(char)
# else:
#     print("END")

# ##range()
# seq = range(5)

# for i in seq:
#     print(i)
# print(range(5))

for i in range (2,10): ##range (start , stop)
    print(i)

for i in range (2, 10,2):
    print(i)

##pass statement:
for i in range(5):
    pass
if i > 5:
    pass
print("shrestho")