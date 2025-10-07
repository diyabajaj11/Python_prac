a=int(input("entr 1st no:"))
b=int(input("enter 2nd no:"))

if(a>b):
    print(a,"is greater than",b)
elif(b>a):
    print(b,"is greater than",a)
else:
    print("both same")



res="greater" if a>b else "small"
print(res)