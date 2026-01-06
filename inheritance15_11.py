class Person:
    def __init__(self,name,age,salary):
        self.name=name#public
        self._age=age    #protected
        self.__salary=salary#private
        
    #greter to private
    def get_salary(self):
        return self.__salary
    def greet(self):
        print("hello from person")
    
        
class Employee(Person):
    def __init__(self,name,age,salary,post):
        super( ).__init__(name,age,salary)
        self.post=post
    def greet(self):
        super().greet()
        print("hello from employee")
    
        
p1=Person("raj",23,100000 )
print (p1.name)
print (p1._age)
print (p1.get_salary())
print (p1.greet())

        
e1=Employee("partha",23,200000,"boss" )
print (e1.name)
print (e1._age)
print (e1.get_salary())
print (e1.post)
print (e1.greet())