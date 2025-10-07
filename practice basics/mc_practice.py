import numpy as np

c1=[1,1,1,1]
c2=[1,-1,1,-1]
c3=[1,1,-1,-1]
c4=[1,-1,-1,1]
rc=[]

d1=int(input("enter d1:"))
d2=int(input("enter d2:"))
d3=int(input("enter d3:"))
d4=int(input("enter d4:"))

r1=np.multiply(c1,d1)
r2=np.multiply(c2,d2)
r3=np.multiply(c3,d3)
r4=np.multiply(c4,d4)

res_cha=r1+r2+r3+r4

print("res cha is:",res_cha)

channel=int(input("enter statio to listen:c1=1,c2=2,c3=3,c4=4"))

if channel==1:rc=c1
if channel==2:rc=c2
if channel==3:rc=c3
if channel==4:rc=c4

inner_prod=np.multiply(res_cha,rc)

print("inner produt is:",inner_prod)
res1=sum(inner_prod)

data=res1/len(inner_prod)
print("data bit sent was:",data)