info = {
    "name":"diya",
    "age" : 21,
    "college" : "MMCOE",
    "subjects" :{
        "maths" : 54,
        "python" : 98
    }
}
print(info)
print("all keys are:")
print(info.keys())
print(list(info.keys()))
print("length of dict")
print(len(info))
print("length of list dict")
print(len(list(info.keys())))

print("values:")
print(info.values())
print(list(info.values()))
print("item method:")
print(info.items())
print("in list - items")
pairs=(list(info.items()))
print(pairs[0])
print(pairs[1])
print(info["name"])   #error if we change name as name1 or other 
print(info.get("college"))   #using get no error , it will show none value

print("update")
info.update({"city":"banglore"})
print(info)

new_info={"area":"majestic","age1":45}
info.update(new_info)
print(info)

