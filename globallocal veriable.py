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