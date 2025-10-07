#update , convert to list
x=("apple","cherry","mango")
print(x)
y=list(x)
y[1]="kiwi"
x=tuple(y)
print(x)

#append, convert to list
tup=("apple","mango")
y=list(tup)
y.append("kiwi")
tup=tuple(y)
print(tup)

#ad tuple to tuple
tup1=("apple","peru")
y=("orrange",)
tup1+=y
print(tup1)

#remove
tup3=("apple","mango","cherry")
y=list(tup3)
y.remove("mango")
tup3=tuple(y)
print(tup3)

# del(tup3)    it will show error bcoz tup3 no longer exits 
# print(tup3)


#unpacking
fruits=("apple","mango","bannana")
(green,orange,yellow) =fruits
print(green)
print(orange)
print(yellow)

fruits2=("chikoo","peru","cherry","strawberry","raspberry")
(brown,green,*red)=fruits2
print(brown)
print(green)
print(red)

print("fruits 3")
fruits3 = ("apple", "mango", "papaya", "pineapple", "cherry")

(green, *tropic, red) = fruits3

print(green)
print(tropic)
print(red)



#join tuple
tuple11=("a","b")
tuple12=(1,2,3)
tuple13=tuple11+tuple12
print(tuple13)

#multiple
fruits1=("Apple","mango","banana")
tup2=fruits1*2
print(tup2)