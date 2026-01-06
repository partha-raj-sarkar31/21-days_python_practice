#polymorphism:
len("raj")
len([1,2,5,9])
#method overloading:diffrent parameter
class Calculator:
    def add(self,a,b):
        return a+b
    def add(self,a,b,c):
        return a+b+c
    def add(self,a,b,c,d):
        return a+b+c+d
cal.Calculator( )
cal.add(5+10)#cant work like this
cal.add (1+2+3+4)#only work       
#solve
class Calculator:
    def add(self,a=0,b=0,c=0,d=0):
        return a+b
     #or 
    def add(self, *arg):
        return sum(arg)   
cal.Calculator()
cal.add(1+2)
cal.add(1+2+3)
cal.add(1+2+3+4)       

#method overriding:multi class with same method

class Animal:
    def sound(self)
    print("make sound")
class Dog (Animal):
    def sound(self)
    print("make Bark")
class Cat(Animal):
    def sound(self) #overriting parent method
    print("make mew")    
    
#runtime polymorphism    

a=Animal( )
a.sound()
d=Dog( )
d.sound()
#or
animals=[Dog(),Cat( ),Animal()]
for i in animals:
    i.sound( )
    
    
#Duck typing(polymorphism function)

class Dog:
    def speak(self)
    print ("Barking")    
class Cat:
    def speak(self)
        print ("Mewing")    
        
 def make_sound(animal):
    animal.speak( )       
    
make_sound(Dog( ))
make_sound(Cat( ))
    
    
def perform_task(tool):
    print (tool.use())
    
perform_task(pen())
perform_task(Eraser())
#abstract for exact method template
from abc import ABC,abstractmethod

class Animal(ABC):#Abstract Base Class
    @abstractmethod
    def speak(self):
        pass
class Dog(Animal):
    def speak(self):
        print("Barking")        
d1=Dog( )
d1.speak()