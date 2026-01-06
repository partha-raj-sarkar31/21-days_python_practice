day--18
#Python Module(its a file-> name.py)
Create--
def gretting (name):
    print("Hello",name) #now save as my_module

Use--        
import my_module

my_module.gretting("raj")


#built in module(math)

import math

print("Square root:", math.sqrt)
math.pow(2,3)
math.pi
math.factorial(5)

#random module(generate random num)

import random
random.randid(1,10)
random.sample(range(1,50),10)
random.random( )#no arg (0-1)float
random.choice(["raj","partha"]) #chose 1

#Datetime
import datetime

Now= datetime.datetime.now( )
print(Now)

#os(intarect with OS)

import os
os.getcwd()#current working directory
os.listdir()# see all dir
os.mkdir("test")
os.rmdir("test")

#Packeges
#A directory containing module and special __init__.py file

#Steucture learge project

Create a Directory
Add Modules
include __init__.py
Add Sub packeges(optional)
import Modules

from Student import details

#python Built-in packeges
interna packeges-> alwas available,just import
external-> run "pip instal packege_name" before using

Numpy,pandas,OpenCV(cv2),Matplotlib


#Libray


#Populer libray




