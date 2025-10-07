from array import*

val=array('i',[-1,-6,-10,-1,-44,-88,-2,0])
max=val[0]
for i in range(0,len(val)):
    if(val[i]>max):
        max=val[i]

print("max no is:",max)