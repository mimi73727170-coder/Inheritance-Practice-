class Animal :
    def speak(self) :
        print("Animal makes a sound")

class Dog(Animal) :
    pass

dog1 = Dog()
dog1.speak()

class person :
    def greet(self) :
        print("Hello")

class student(person) :
    pass
student1 = student()
student1.greet()

class vehicle :
    def start(self) :
        print("start")

class car(vehicle) :
    pass
car1 = car()
car1.start()

class Animal :
    def eat(self) :
        print("eat")

class cat(Animal) :
    pass 
animal1 = Animal()
animal1.eat()

