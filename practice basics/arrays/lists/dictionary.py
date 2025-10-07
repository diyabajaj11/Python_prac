dict={
    "name":"diya",
    "marks":90,
    "info":["puene","delhi"],
    "topic":("dict","set"),
    33:44
}

print(dict)
print(type(dict))
print(dict["name"])
dict["name"]="priti"
print(dict)

null_dict={}
print(null_dict)

student={
    "name":"diya",
    "score":{
        "math":88,
        "phy":88.
    }
}
print(student)
print(list(student.keys()))
print(student.values())
print(student.items())
print(student["name"])
print(student.get("name"))
student.update({"city":"bang"})
print(student)

marks={}
x=int(input("enter phy"))
marks.update({"phy":x})

y=int(input("enter chem"))
marks.update({"chem":y})

print(marks)
