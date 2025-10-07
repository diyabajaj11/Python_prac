def reverse(arr,start,end):
    while(start<end):
        arr[start],arr[end]=arr[end],arr[start]
        start+=1
        end-=1

def rotation_right(arr,n,d):
    reverse(arr,0,d+1)
    reverse(arr,n-d,n-1)
    reverse(arr,0,n-1)


arr=[1,2,3,4,5,6,7,8]
n=len(arr)
d=int(input("enetr position to shift right:"))

print("original array is:",arr)
rotation_right(arr,n,d)
print("after right rotation by",d,"position is:",arr)