list=[2,1,3]
print(list)
#append
list.append(4)
print(list)
#sort in ascending
list.sort()
print(list)
#sort in descening
list.sort(reverse=True)
print(list)

#sorting and reversing sorting for string datatype
list2=["banana","apple","litchi","mango"]
list2.sort()
print(list2)
list2.sort(reverse=True)
print(list2)

#characters
list3=["d","a","l","e","w"]
list3.sort()
print(list3)
list3.sort(reverse=True)
print(list3)

#reverse
list4=[22,55,33,7,2,4]
list4.reverse()
print(list4)

list5=[2,3,1]
list5.insert(1,5)
print(list5)


#remove 1st occurence
list6=[2,1,3,1]
list6.remove(1)
print(list6)

list7=[2,1,7,1,3]
list7.pop(2)   #7 elements at index 2
print(list7)

list7.clear()  #clears all elements from list
print(list7)

list8=[2,2,4,5,2]   #counts occurence of ele
x=list8.count(2)
print(x)
