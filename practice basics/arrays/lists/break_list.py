a=[1,2,3,4,5,6,7,8,9]
n=int(input("enter no:"))

res=[a[i:i+n] for i in range(0,len(a),n)]
print(res)