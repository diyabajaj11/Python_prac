def simple_interest(p,n,r):
    si=(p*n*r)/100
    return si
    
    
p=int(input("Enter principle amount:"))
n=int(input("enter years:"))
r=float(input("Enter rate:"))

print("simple interest is:",simple_interest(p,n,r))
