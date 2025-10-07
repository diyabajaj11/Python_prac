word="learning"
with open(r"arrays\lists\files\practice.txt","r") as f:
    data=f.read()
    print(data)
    if(data.find(word)!=-1):
        print("found")
    else:
        print("not found")

        
   