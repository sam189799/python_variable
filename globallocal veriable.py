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