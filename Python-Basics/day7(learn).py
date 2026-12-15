##FILE Read/Write, InputOutput
f = open("demo.txt","r")
data = f.read()
print(data)
print(type(data))
f.close()

#data = f.read(5) / 5 ta letter pora jabe just
#data = f.readline() / 1st line read kora jabe.

##Writing to a file
f = open ("demo.txxt", "w")
f.write("I am Shrestho.I want to learn Data Science.")
f.close()