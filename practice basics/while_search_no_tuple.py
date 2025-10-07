tuple=(1,4,9,16,25,36,49,64,81,100)
print(tuple)
print("length is:")
print(len(tuple))


x=int(input("entre no to search:"))
i=0
while i<len(tuple):
    if(tuple[i]==x):
        print("found at idx",i)
        break
    i+=1
else:
    print("number not found")

    
    
    

