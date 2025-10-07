list=[22,3,4,5,6,7,8]
for val in list:
    print(val)

print("for loop in tuple:")
tup1=(2,3,4,5)
for val1 in tup1:
    print(val1)

print("for loop with else:")
for val in list:
    print(val)
else:
    print("END")

str="geeks for geeks"
for char in str:
    if(char == 'o'):
        print("o found")
        break
    print(char)
else:
    print("enddd")