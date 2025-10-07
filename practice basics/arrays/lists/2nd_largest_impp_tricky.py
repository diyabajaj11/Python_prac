list=[33,4,2,77,8,9999,0,-33]
print(list)

first=second=float('-inf')
for num in list:
    if(num>first):
        second=first
        first=num
    elif first>num>second:
        second=num

print("2nd largest is:",second)
