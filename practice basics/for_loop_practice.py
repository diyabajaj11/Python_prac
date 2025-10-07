list=[1,2,3,4,5,66666]
for el in list:
    print(el)

tup1=(1,2,3,4,5,6,7,7)
idx=0
for val in tup1:
    if(val == 7):
        print(" number found at idx",idx)
        break
    idx+=1
        