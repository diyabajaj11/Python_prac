def check():
    word="learning"
    with open(r"arrays\lists\files\practice.txt","r") as f:
     data=f.read()
     print(data)
     if(data.find(word)!=-1):
        print("found")
     else:
        print("not found")
check()
    
def chek_line():
   word="learning"
   data=True
   line_no=1
   with open(r"arrays\lists\files\practice.txt","r") as f:
      while data:
        data=f.readline()
        if (word in data):
           print(line_no)
           return
        line_no+=1
   return -1
chek_line()