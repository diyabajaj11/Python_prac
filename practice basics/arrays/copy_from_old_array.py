#important tricky
from array import*

vals=array('i',[1,2,3,4,5])
newarray=array(vals.typecode,(a*a for a in vals))

for e in newarray:
    print(e)