def add(arr,n,d):
    for i in range(0,d):
        x=arr[0]
        for j in range(0,n-1):
            arr[j]=arr[j+1]

        arr[n-1]=x

arr=[11,22,33,44,88,9]
n=len(arr)
d=int(input("enetr position to split from:"))
print("original array is:",arr)
add(arr,n,d)

for i in range(0,n):

    print(arr[i],end=' ')
