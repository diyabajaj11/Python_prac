list=[22,1,33,5,90,0,-4]
print(list)
n=int(input("enteer no:"))

i=0
while i<len(list):
    if n>len(list):
        print("range out")
        break
    
else:

    list.sort()
print("sorted list is:",list)

l=len(list)
print(n,"th last ele is:")
print(list[l-n])
