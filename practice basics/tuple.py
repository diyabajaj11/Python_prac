#tuple is immutable(cannot be chnaged)
tup=(5,3,2,9)
print(tup)
print(type(tup))
print(tup[0])
print(tup[2])
print(tup[-1])  #9

tup2=()
print(tup2)
print(type(tup2))
#tup[1]=2    not possible

tup3=(3,)   #here comma is necessary or python will consider it as int
print(type(tup3))

#slicing of tuple
tup4=(2,4,3,6,4,7)
print(tup4[1:4])
print(tup4[:5])
print(tup4[0:])
print(tup4[-2:-5])

tup5=("apple","mango","cherry","mango","apple")
print(tup5)

print(len(tup5))

if "cherry" in tup5:
    print("yes present")
else:
    print("not present")