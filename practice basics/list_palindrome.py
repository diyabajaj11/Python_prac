list=[1,2,3,2,1]
print(list)
list2=list.copy()
list2.reverse()
list3=list2
print(list3)
if(list3==list):
    print("panlindrome")
else:
    print("not a palindrome")


list11=["m","a","a","o"]
print(list11)
list21=list11.copy()
list21.reverse()
list31=list21
print(list31)
if(list31==list11):
    print("palindrome")
else:
    print("not palindrome")