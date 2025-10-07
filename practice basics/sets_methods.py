#add method set.add(el)
set1={11,22,33,44,"diya","sushrut",433.443}
print(set1)

print(set1.add(84747))
print(set1)



collection=set()
collection.add(1)
collection.add(2)
collection.add(3)
collection.add(2)
collection.add("apple")
collection.add((11,22,33))  #can add tuple
#collection.add([1,2,3])  #cannot add list
print(collection)

#remove an element
collection.remove(2)
#collection.remove(7)   key error
print(collection)

set1.remove("diya")
print(set1)

print("length is:")
print(len(collection))
#clear method
collection.clear()
print(collection)
print(len(collection))

#pop method - removes random value
print("pop method:")
library={"books","apna college","mmcoe","students"}
print(library.pop())
print(library.pop())
