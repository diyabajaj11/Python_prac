def co_in(p,r,t):
    a=p*(pow(1+r/100),t)
    CI=a-p
    return CI
 
    
p=int(input("enetr amt:"))
r=int(input("enter interest rate:"))
#n=int(input("enter no of times interest is compounded:"))
t=int(input("enetr years:"))

print("compound interest is:",co_in(p,r,t))
