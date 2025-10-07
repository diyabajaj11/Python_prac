a=int(input("enter marks for maths sub:"))
b=int(input("enetr marks for chem subject:"))
c=int(input("enter for physics:"))

subjects={}
print(subjects)

subjects.update({"maths":a})
print(subjects)
subjects.update({"chem":b})
print(subjects)
subjects.update({"physics": c})
print(subjects)

print("final dict is:")
print(subjects)

  #or other method
  
marks={}
x=int(input("enter phy:"))
marks.update({"phy":x})

x=int(input("enter phy:"))
marks.update({"che":x})

x=int(input("enter phy:"))
marks.update({"maths":x})

print(marks)
