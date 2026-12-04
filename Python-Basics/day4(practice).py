# store following word meanings in a python dictionary
dictionary = {
    "cat" : "a small animal",
    "table" : ["a piece of furniture","list of facts & figures"]
    }
print(dictionary)

# you are given a list of subject for student.Assume one classroom is required for 1 subject.How many classrooms are needed by all students.
sub = {
    "python" , "java" , "c++", "python", "javascript", "java", "python","java","c++","c"
}
print(len(sub))

#WAP to enter marks of 3 subject from the user and store them in a dictionary.start with an empty dictionary and add one by one.use subject name as key & marks as value
# marks = {}

# a = int(input("enter phy marks : "))
# marks.update({"phy" : a})

# b = int(input("enter che marks : "))
# marks.update({"che" : b})

# c = int(input("enter math marks : "))
# marks.update({"math" : c})

# print(marks)

#Figure out a way to store 9 & 9.0 as separate values in the set.(you can take help built-in data type)
value = {9, "9.0"}
print(value)

#using built-in data type
values = {
    ("float" , 9.0),
    ("int" , 9)
}
print(values)