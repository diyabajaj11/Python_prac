list=[1,2,33,4,33,2,11,0,5,2]
count=0
for i in range(0,len(list)):
    for j in range(i+1,len(list)):
        if (list[j]==list[i]):
            count+=1