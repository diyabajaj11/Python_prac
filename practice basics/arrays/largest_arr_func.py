def largest(arr,n):
    max=arr[0]
    for i in range(0,n):
        if(arr[i]>max):
            max=arr[i]
    return max

arr=[1,2,3,4,5]
n=len(arr)
print(arr)
print("largest no of array is:",largest(arr,n))
