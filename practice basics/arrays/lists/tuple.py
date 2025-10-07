tuple=(22,33,44,5,6)
print(tuple)
print(type(tuple))
print(tuple[0])
print(tuple[1:3])
print(tuple.index(22))
print(tuple.count(33))

movies=[]
mov1=input("enter 1")
m2=input("enter 2")
m3=input("emter 3")
movies.append(mov1)
movies.append(m2)
movies.append(m3)
print(movies)

list1=[1,2,1]
list2=[1,2,1]
cp_list1=list1.copy()
cp_list1.reverse()
if(list1==cp_list1):
    print("yes")
else:
    print("no")