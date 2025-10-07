# f=open("demo2.txt","r")
# line1=f.readline()
# print(line1)

# line2=f.readline()
# print(line2)

# f.close()


# f=open("demo2.txt","a")
# f.write("new line")

# f.close()


# f=open("demo2.txt","r+")
# f.write("abc")
# print(f.read())
# f.close()


# with open("demo2.txt","r") as f:
#     data=f.read()
#     print(data)

# with open("demo2.txt","w") as f:
#     f.write("hi pep")


import os
os.remove("demo2.txt")