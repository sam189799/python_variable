#global veriable global function kp modify krta he
x = 10
def my_function():
    global x
    x = 20
my_function()
print(x)

#local veriable function ke andr bnaya gya variable 
def my_function():
    x = 20
    print(x)
my_function()

#LEGB RULE
# L – Local
# E – Enclosing
# G – Global
# B – Built-in
#Local Variables -- created inside a funx. & only be used inside that funx
def demo():
    x = 10
    print(x)

demo()

#Global Variables -- created outside all func. whole program can read it
x = 30

def demo():
    print(x)

demo()

#nested function = ek function ke andr dusra function  define krna he 
def outer():
    print("This is outer function")
    def inner():
        print("This is inner function")
    inner()
outer()


#nonlocal veriable inner function se outer function ko chnage krna ho
def outer():
    x = 10

    def inner():
        nonlocal x
        x = 20
        print("Inner:", x)

    inner()
    print("Outer:", x)

outer()


#namespace collection of veriable, function and object
x = 10
y = 20
def demo():
    a = 30
    print(a)
demo()
print(x)
print(y)

#LEGB IN action   #LOCAL=current function ke andr search krta he
x = "Global"      #ENCLOSING= agr local function me nhi milta to outer function me checck krte he 
                  #GLOBAL= LOCLA OR enclosing  me nhi milta to global function me search krte he 
def outer():      #built in = suru ke tino me na ho to python built in scope me search krta he 
    x = "Enclosing"
    def inner():
        x = "Local"
        print(x)
    inner()
outer()

#unboundlocal error 
n = 1
def f():
    global n
    n += 1
f()
print(n)

#nameerror
y = 5
def f():
    y = 5
f()
print(y)

#syntaxerror(nonlocal)

'''def outer():
    def inner():
        nonlocal x
        x = 10

    inner()

outer()'''

def outer():
    x = 5

    def inner():
        nonlocal x
        x = 10

    inner()
    print(x)

outer()


'''x = 10

def demo():
    x = 20
    global x
    print(x)

demo()'''

x = 10

def demo():
    global x
    x = 20
    print(x)

demo()
print(x)

#syntaxerror(non local)
def outer():
    z = 5
    def inner():
        nonlocal z 
        z += 10

    inner()
    print(z)

outer()

#p1
a = 5
def f():
     a = 10
     print(a)
f()
print(a)

#p2
total = 0 
def add(n):
     global total
     total = total + n 

add(5)
print(total)

#p3
def outer():
    n = 1
    def inner():
        nonlocal n
        n = n * 3

    inner()
    inner()
    return n 

print(outer())