list=[44,2,66,0,-5,6,-10]
print(list)
min=list[0]

for i in range(0,len(list)):
    if(list[0]>list[i]):
        min=list[i]
    
print("smallest ele is:",min)
