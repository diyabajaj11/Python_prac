with open(r"arrays\lists\files\even_nos.txt","r") as f:
    data=f.read()
    print(data)

count=0
num=data.split(",")
print(num)
for val in num:
    if(int(val)%2==0):
        count+=1
print(count)


# num=""     from scratch
# for i in range(len(data)):
#     if(data[i]==","):
#         print(int(num))
#         num=""
#     else:
#         num+=data[i]