# # Create a new file "practice.txt" using Python and add the
#     # following data in it:
#     # Hi everyone
#     # we are learning File I/O
#     # using Java.
#     # I like programming in Java
# # with open("practice.txt", "w") as f:
# #     f.write("Hi everyone\nwe are learning File I/O\nusing Java.\n")
# #     f.write("I like programming in Java")


# # Write a function that replaces all occurrences of "java"
# # with "python" in the above file
# # with open("practice.txt", "r") as f:
# #     data = f.read()

# # new_data= data.replace("Java", "Python")
# # print(new_data)

# # with open ("practice.txt", "w") as f:
# #     f.write(new_data)

# ## Search if the word "learning" exists in the file or not
# word = "learning"
# with open("practice.txt", "r") as f:
#     data = f.read()
#     if(data.find(word) != -1):
#         print("Found")
#     else:
#         print("Not Found")

# # Write a function to find in which line of the file the word
# #"learning" occurs first. Print -1 if not found
# def check_for_line():
#     word = "Python"
#     data = True
#     Line_no = 1
#     with open ("practice.txt","r") as f:
#         while data:
#             data = f.readline()
#             if(word in data):
#                 print(Line_no)
#                 return
#             Line_no += 1
#     return -1
# check_for_line()

## From a file containing numbers separated by commas,
# print the count of even numbers.
count = 0
with open ("demo1.txt", "r") as f:
    data = f.read()

    nums = data.split(",")
    for val in nums:
        if(int(val) % 2 == 0):
            count += 1

print(count)
       