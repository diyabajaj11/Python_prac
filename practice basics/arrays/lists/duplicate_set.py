a=[2,1,33,45,6,1,2,3,0,33]

s=set()
dup=[]

for n in a:
    if n in s:
        dup.append(n)
    else:
        s.add(n)
print(dup)


