s = {10, 20, 30, 40, 50}
print(s)
print(type(s))


my_list = [10, 20, 30, 10, 20, 40]
my_set = set(my_list)

print(my_set)
print(type(my_set))

#convert list to set 
l = [10, 20, 30, 10, 20]
s = set(l)

print(s)
print(type(s))

#blanck set print
s = set()
print(s)
print(type(s))

# counting number in set
s = {10, 20, 30, 40, 50, 50}
print(len(s))

#get max value
my_set = {10, 50, 20, 80, 30}
print(max(my_set))

#get min value
my_set = {10, 50, 20, 80, 30}
print(min(my_set))

#add element
s = {10, 20, 30}
s.add(40)
print(s)

#remove element
s = {10, 20, 30}
s.remove(20)
print(s)

#discard
s = {10, 20, 30, 40}
s.discard(20)
print(s)

s = {10, 20, 30}
s.discard(50)
print(s)


#union opretion
a = {10, 20, 30, 40}
b = {30, 40, 50, 60}
c = a.union(b)
d = a.intersection(b)
print(c)
print(d)



