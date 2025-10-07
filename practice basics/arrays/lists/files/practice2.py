with open(r"arrays\lists\files\practice.txt","r") as f:
    data=f.read()

new_data=data.replace("java","python")
print(new_data)

with open(r"arrays\lists\files\practice.txt","w") as f:
        f.write(new_data)
