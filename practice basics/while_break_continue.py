print("break") 
i=1
while i<=5:
     print(i)
     if(i==3):
         break
     i+=1

print("continue")
j=0
while j<=5:
    if(j==3):
        j+=1
        continue
    print(j)
    j+=1
         