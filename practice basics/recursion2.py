
# n=int(input("enter n:"))

# def print_no(n):
#     if(n==10):
#         return
#     print(n)
#     print_no(n+1)
#     print("end")

# print_no(n)


#factorial
# n=int(input("enter n"))

# def fact(n):
#     if(n==0 or n==1):
#         return 1
#     else:
#         return fact(n-1)*n
    
# print(fact(n))


#sum of 1st n natural nos
# n=int(input("enter n"))

# def nos(n):
#     if(n==0):
#         return 0
#     return nos(n-1)+n

# print(nos(n))


#to print ele in list
list=["a","b","c","d"]

def list_nos(list,idx=0):
    if(idx==len(list)):
        return
    print(list[idx])
    list_nos(list,idx+1)
list_nos(list)

