dict={
    "name":"diya",
    "age":21,
    "marks":[98,95,90]
}
print(dict)

info={
    "name":"MMCOE",
    12:"ENtC,coding",
    "is_adult":"True",
    "marks":93.2,
    "subjects":["python","C","DSA"],
    "topic":("tuple","list")
}
print(info)
print(type(info))
print(info["name"])
print(dict["age"])
print(info["subjects"])
dict["name"]="shreya"   #assign new value
print(dict) 
dict["surname"]="bajaj"
print(dict)

#empty dictionary
null_dict={}
print(null_dict)

#nested dict
student={
    "name":"diya",
    "score":{
        "Chem":90,
        "phy":89,
        "math":99
    }
}
print(student)
print(student["score"])
print(student["score"]["math"])


cars={
    "brand":"ford",
    "number":667,
    "year":456,
    "year":345
}
print(cars)
