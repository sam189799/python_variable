#read file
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
