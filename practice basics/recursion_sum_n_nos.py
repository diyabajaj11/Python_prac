def sum(n):
    if(n==0):
        return 0
    
    return sum(n-1) + n


x=int(input("enter any no:"))

print("sum is:",sum(x))