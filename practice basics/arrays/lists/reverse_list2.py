list=[2,3,4,5,6,7,665,443]
print(list)
start=0
end=len(list)
while start<end:
    list[start],list[end-1]=list[end-1],list[start]
    start+=1
    end-=1
print(list)
