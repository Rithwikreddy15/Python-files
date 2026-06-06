class animal:
    def eat(self):
        print("animal is eating")
class dog(animal):
    def eat(self):
        print("dog is eating")
my_dog=dog()
my_dog.eat()