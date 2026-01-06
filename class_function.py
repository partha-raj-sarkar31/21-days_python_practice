def sey_hello():
    print("hello")
    
    
sey_hello()    
#argument
def great(name):
    print("hello " +name)
    
great("raj")    

#argument
def about(name,age):
    print("hello " + name +"age :" + age)
    
about("raj",50)
#mul
def multi(*arg):
    for i in arg:
    print(i)
    
multi("raj",50,3.59)

#keyword
def kids(child3, child2, child1):
    print ("the youngest is" +child3)
kids(child1="koly",child2="poly",child3="joly")

#default parameter
def country(name=",Norway"):
    print("i am from " +name)  
country("swdeen")
country()             
#empty fn


#return value
def add(a,b):
    return a+b
result =add(5, 3)
print("result is" +result)

