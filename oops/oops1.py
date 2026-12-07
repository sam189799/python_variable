class Human:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city

    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("City:", self.city)


target = Human("Chintu", 23, "Beawar")

target.display_info()

#chnage the property of object
class Human:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city

    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("City:", self.city)


target = Human("Chintu", 23, "Beawar")

target.display_info()

# Change object properties
target.name = "Rahul"
target.age = 25
target.city = "Jaipur"

print("\nAfter changing properties:")
target.display_info()

#delete an object
class Human:
    def __init__(self, name, age):
        self.name = name
        self.age = age

target = Human("Chintu", 23)

print(target.name)

# Delete object
del target

#existence
class Human:
    def __init__(self, name, age):
        self.name = name
        self.age = age

target = Human("Chintu", 23)

print(hasattr(target, "name"))
print(hasattr(target, "age"))
print(hasattr(target, "city"))



#car property
class Car:
    def __init__(self, brand, color, price):
        self.brand = brand
        self.color = color
        self.price = price

car1 = Car("BMW", "Black", 5000000)

print(car1.brand)
print(car1.color)
print(car1.price)



#discount code
class Car:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def discount(self, percentage):
        discount_amount = self.price * percentage / 100
        final_price = self.price - discount_amount

        print("Car:", self.brand)
        print("Original Price:", self.price)
        print("Discount:", discount_amount)
        print("Final Price:", final_price)


car1 = Car("BMW", 5000000)

car1.discount(10)




