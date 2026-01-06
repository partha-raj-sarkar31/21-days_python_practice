#fn reccursion
def sum_n(n):
    if n==0:
        return 0
    return n+sum_n (n-1)
    
#factorial
def factorial(n):
    if n==1:
        return 1
    return n*factorial(n-1)
print(factorial(5))



#lambda function (anonymous fn)
square=lambda x: x*x
print(square(5))



#map function
nums = [1,2,3,4]
square =list(map(lambda x: x*x,nums))
print(square)
#filter fn
nums = [1,2,3,4]
square =list(filter(lambda x: x%2==0 ,nums))
print(square)
#reduce fn
from functools import reduce

nums = [1,2,3,4]
total =reduce(filter(lambda x,y: x+y,nums))
print(total)
#fn Decorators
def my_decorator (func) :
    def wrapper( ):
        print("before fn run")
        func()
        print("after fn run")
    return wrapper

@my_decorator
def say( ):
    print ("hello")
say()    