list1=[1,2,3,4]
store=[]
for i in list1:
    store.append(i)

for j in range(len(store)):
    if store[3]>store[2]:
       store[3],store[2] = store[2],store[3]
       print(i)
      # c=j+1
for c in store:
    x=i
    if store[2]>store[1]:
     store[2],store[1] = store[1],store[2]
     print(j)



def fact(n):
    result = 1     
    while n >0:         
        result *= n      
        n-=1              
    return result  
y=fact(3)
print(y)

#for multiplying by defining the function and executing after the function
def click(num):
    c = ""
    for i in range(11):
        #c += f"{num} * {i} = {num * i}\n"
    #return c
       c += f"{num * i}\n"
    return(c)
    
y=click(2)
print(y)

##prime numbers
def prime(n):
    if n<=1:
        return("is not a prime number")
    if n==2:
        return("is prime")
    for i in range(2,n):
        if n%i == 0 :              #logic 
            return ("is not prime")
        else:
            return("is prime")
x=prime(4)
print(x)

#fibonacci series  using for loop
def fib(n):
  fibseries = [0,1]                                    ## assingning what fibseries is
  for i in range(1,n-1):         
    fibseries.append(fibseries[-1]+fibseries[-2])      ##formula
  return fibseries
c=fib(5)
print(c)

#factorial using for loop 
def fact(n):
  i=0
  f=1
  for i in range(1,n+1):
        f=f*i
        i=n-1 
  return f
c=fact(3)
print("factorial OF","is",c) 