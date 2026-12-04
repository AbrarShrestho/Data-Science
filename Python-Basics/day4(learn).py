#Dictionary

info = {
    "key" : "value",
    "name" : "apnacollege",
    "learning" : "python",
    "age" : 23,
    "marks" : 85.5,
    "subject" : ["python", "java", "cpp"]
}

print (info)
print(type(info))
print(info["name"])
print(info["age"])

info["name"] = "Shrestho"
info ["surname"] = "Abrar"

print(info)

null_dict = {}
null_dict ["name"] = "Raiyan"
print(null_dict)

## Nested Dictionary ##
student = {
    "name" : "Raiyan shrestho",
    "subject" : {
        "phy" : 90,
        "bio" : 89
    }
}
print(student)
print(student["subject"])
print(student["subject"]["phy"])

## Dictionary Methods ##

#myDict.keys() : return all keys
print(student.keys())
print(len(student))

#myDict.values() : return all values
print(student.values())
print(list(student.values()))

#myDict.items() : return all (key,val) pairs as tuples
print(student.items())
pairs = list(student.items())
print(pairs[0])

#myDict.get("key") : return the key according to value
print(student["name"])
print(student.get("name"))

#print(student["name1"]) #error
print(student.get("name1")) #no error -> none

#myDict.update(newDict) : inserts the specified items to the dictionary 
student.update({"city": "Dhaka"})
print(student)

new_dict = {"city":"dhaka"}
student.update(new_dict)
print(student)

########################################
## Set ##
collection = {1, 2, 3, 4}
print(collection)
print(type(collection))

sett = {1, 2, 2, 2, 4, "hello", "hello", "world"}
print(sett)
print(len(sett)) #total number of items

colect = set() #empty set syntax
print(type(colect))

## Set Methods ##
# set.add(el) :adds an element
colect.add(1)
colect.add(2)
colect.add(2)
colect.add(4)

colect.remove(1)
#colect.remove(5) #error : value exixt na korle error ashbe
print(colect)
colect.add((5,7,9,8)) #tuple pass kora jabe
print(colect)
colect.clear()
print(colect)
print(len(colect))

## set.Pop() : removes a random value ##
col = {"hello", "raiyan", "python", "coding", "java"}
print(col.pop())
print(col.pop())

## set.union (set2) : combines both set value and return new
set1 = {1, 2, 3}
set2 = {2, 3, 4}
print(set1.union(set2))

## set.intersection (set2)
print(set1.intersection(set2))
