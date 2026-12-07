'''#read file
file = open("Hello Python.txt", "r")
content = file.read()
print(content)
file.close()

#write file existing file ko delete krta he new content add krte he 
file = open("Hello Python.txt", "w")
file.write("Hello Python")
file.close()

#append file a mode adds new data without deleting old data
file = open("Hello Python.txt", "a")
file.write("\nWelcome to Python")
file.close()

#read line by line 
file = open("data.txt", "r")
for line in file:
    print(line)
file.close()
'''
#Python automatically closes the file when the block finishes.
with open("data.txt", "r") as file:
    content = file.read()
    print(content)


#student detail
with open("student.txt", "w") as file:
    file.write("Name: Chintu\n")
    file.write("Branch: ECE\n")
    file.write("College: Arya College\n")

with open("student.txt", "r") as file:
    print(file.read())
