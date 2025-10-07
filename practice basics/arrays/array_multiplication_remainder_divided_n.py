def multi(arr,s,n):
    mul=1
    for i in range(0,s):
     mul=mul*arr[i]
    
    r=mul%n
    return r


arr=[100, 10, 5, 25, 35, 14]
n=int(input("enter any no:"))
s=len(arr)
print("remainder is:",multi(arr,s,n))
