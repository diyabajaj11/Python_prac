list=["apple","mango","litchi","chikoo","pineapple"]
print("original list is:",list)
n=len(list)
temp=list[0]
list[0]=list[n-1]
list[n-1]=temp

print("list after interchange:",list)

#or   last element is -1
#list[0],list[-1]=list[-1],list[0]
