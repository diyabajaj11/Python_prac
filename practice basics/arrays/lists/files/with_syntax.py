with open(r"arrays\lists\files\demo.txt","r") as f:
    data=f.read()
    print(data)

with open(r"arrays\lists\files\demo.txt","w") as f:
    f.write("im shreya")