def factorial(x):
    fact=1
    for i in range (x,0,-1):
        fact=fact*i
    return fact
    
n=int(input("enter no:"))

res=factorial(n)
print("factorial of no" ,n ,"is:",res)
