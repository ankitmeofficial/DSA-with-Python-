# takeing all the parents properties by the child 
class Animal:

    def eat(self):
        print("Animal is eating")

    def sleep(self):
        print("Animal is sleeping")


class Dog(Animal):

    def bark(self):
        print("Dog is barking")


dog = Dog()

dog.eat()
dog.sleep()
dog.bark()



# single inheritance 
class Parent:
    def show(self):
        print("Parent class")

class Child(Parent):
    pass

obj = Child()
obj.show()



# Multiple Inheritance
class Father:
    def driving(self):
        print("Driving")

class Mother:
    def cooking(self):
        print("Cooking")

class Child(Father, Mother):
    pass

obj = Child()
obj.driving()
obj.cooking()