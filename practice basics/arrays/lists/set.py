nums={1,2,3,4}
print(nums)
set2={1,2,2,2}
print(set2)
print(type(set2))
print(len(set2))

null_set=set()
print(type(null_set))

nums.add("diya")
print(nums)
nums.remove(2)
print(nums)
# nums.clear()
# print(nums)

nums.pop()
print(nums)
nums.pop()
print(nums)

set1={1,2,3}
set2={2,3,4}
print(set1.union(set2))
print(set1.intersection(set2))

marks={9,'9.0'}
print(marks)

values={
    ("float",99.0),
    ("int",9)
}

print(values)