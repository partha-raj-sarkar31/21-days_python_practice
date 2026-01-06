
for i in range(10):
    print(i)
    #0--9
    
#String   
a="Varendra University"     
for i in a:
    print(i)    
    
#List
list=["apple", "banana", 5, 3.99]
for x in list:
    print(x,end=" ")
    
#dictionary
dictionary={"nane" : "raj", "age" : 23, "result" : 3.59}
for i in dictionary:
    print(i,"is",dictionary[i])    

#for_else        
for i in range(3):
    print("number :", i) 
else:
    print("exicute properly")
print("end")
#Casses    
for i in 'python':
    if i== 'h':
        break #loop break korbe
    print(i)        
print("end")

for i in 'python':
    if i== 'h':
        continue #bad dibe
    print(i)        
print("end")

for i in 'python':
    if i== 'h':
        pass #like no work
    print(i)        
print("end")

#Nested for
months=["jan", "feb"]
days=["sun","mon","tue"]
for i in months:
    for j in days:
        print(i,j)        
print("end")



#while
a=0
while (a<5):
    a=a+1
    print("hello world")
print("end")

    
    