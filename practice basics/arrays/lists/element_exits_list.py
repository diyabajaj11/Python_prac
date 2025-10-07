list=[2,4,6,7,4,3,5,5555]
print(list)

n=int(input("enter ele:"))

flag=False
for i in range(0,len(list)):
    if(list[i]==n):
        flag=True
        break
   
if(flag):
    print("ele found")
else:
    print("not found")
