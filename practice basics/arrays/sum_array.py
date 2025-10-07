from array import*

vals=array('i',[1,2,3,4,5,6,7])
sum=0
for i in range(0,len(vals)):
    sum=sum+vals[i]

print("sum of array elements is:",sum)