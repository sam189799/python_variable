class Animal: #parent class
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)

    def eat(self):
        print("Animal is eating")


class Dog(Animal): #child class
    def bark(self):
        print("Dog is barking")


# Create object
animal1 = Dog("Tommy", 3) #animal1 dog class ka object

animal1.display_info() #animal ki information show hoti he
animal1.eat()
animal1.bark() #dog ka apna method hota he


#single heritance
class Animal:
    def eat(self):
        print("Animal is eating")

class Dog(Animal):
    def bark(self):
        print("Dog is barking")

d = Dog()
d.eat()
d.bark()


#multiple heritance
class Father:
    def skills1(self):
        print("Driving")

class Mother:
    def skills2(self):
        print("Cooking")

class Child(Father, Mother):
    pass

c = Child()
c.skills1()
c.skills2()



#multilevel heritance
class Animal:
    def eat(self):
        print("Eating")

class Dog(Animal):
    def bark(self):
        print("Barking")

class Puppy(Dog):
    def play(self):
        print("Playing")

p = Puppy()
p.eat()
p.bark()
p.play()


#hierarichal heritance
class Animal:
    def eat(self):
        print("Eating")

class Dog(Animal):
    def bark(self):
        print("Barking")

class Cat(Animal):
    def meow(self):
        print("Meowing")

d = Dog()
c = Cat()

d.eat()
d.bark()

c.eat()
c.meow()



#hybrid heritance
class Animal:
    def eat(self):
        print("Eating")

class Dog(Animal):
    def bark(self):
        print("Barking")

class Cat(Animal):
    def meow(self):
        print("Meowing")

class Puppy(Dog, Cat):
    def play(self):
        print("Playing")

p = Puppy()
p.eat()
p.bark()
p.meow()
p.play()



#q1
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print("Animal Name:", self.name)
        print("Animal Age:", self.age)


class Dog(Animal):
    def bark(self):
        print("Dog is barking")


# Create Dog object
dog1 = Dog("Tommy", 3)

# Access parent class properties and methods
dog1.display_info()
dog1.bark()