f=open("arrays\\lists\\files\\demo.txt","r")
line1=f.readline()
print(line1)
print(type(line1))
data=f.read()
print(data)

f.close()

