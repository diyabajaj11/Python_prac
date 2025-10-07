dict={
    "name":"sushrut",
    "age":21,
    "type":"true",
    "cgpa":9.8,
    "subjects" :["chem","robotics","mechanical"],
    "topics":("dict","sets","python"),
    12.44:34.23
}

print(dict)
print(type(dict))
print(dict["name"])
print(dict["cgpa"])
dict["name"]="diya"   #overwrite
dict["surnaname"]="bajaj"
print(dict)

#empty dict
null_dict={}
print(null_dict)

student={
    "name":"shreyyaa",
    "score" : {
        "phy" : 98,
        "chem": 97.4,
        "maths" : 94
    }
    # "age" : 22 # type: ignore
}

print(student)
print(student["score"]["maths"])

cars={
    "brand" : "bmw",
    "year" : 4332,
    "year" : 654
}
print(cars)