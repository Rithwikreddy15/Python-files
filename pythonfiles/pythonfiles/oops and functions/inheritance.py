class animal:
    def eat(self):
        print("eating")
        
class dog(animal):
    def bark(self):
        print("barking")
        
d=dog()
d.eat()
d.bark()


#heirachical inheritance

class animal:
    def eat(self):
        print("eating")
        
class dog(animal):
    def bark(self):
        print("barking")
        
class cat(animal):
    def meow(self):
        print("meowing")
        
d=dog()
d.eat()
d.bark()
c=cat()
c.eat()
c.meow()


#multilevel inheritance

class animal:
    def eat(self):
        print("eating")
class pet:
    def play(self):
        print("playing")
class dog(animal,pet):
    def bark(self):
        print("barking")
        
b=dog()
b.eat()
b.bark()
b.play()