#arithmetic operators
a=2
b=3
print(a+b)
print(a-b)
print(a*b)
print(a/b)  #quotient,always a floating value
print(a%b)  #remainder
print(a**b) #a^b, power operator

#relational operators, o/p always true or false
c=10
d=50
print(c!=d)
print(c>=d)
print(c<=d)
print(c<d)
print(c>d)

#assignment operators
num=10
num2=20
num=num+10
print("num is:",num)

num2+=10
print("number is:",num2)
num/=5  #now num is 20
print("mul is:",num)

num3=2
num3**=2
print("power is:",num3)

#logical operator (not)
print(not True)  #op will be true
print(not False)
print(not(a>=b))  #a=2 and b=3 so a>=b is true , not of it is false

#and
val1=True
val2=False
val3=True
print("and operator :",val1 and val2)
print("and oprator :",val1 and val3)
#or
print("or operator:",val1 or val2)
print(c>=d and c==d)
print("or operator :",a==b or a>=b)

print("bitwise operators") #on binary
print(6&3) #and

print(2^3) #xor

print(~2) #inversion

#left shift
print(3<<2)

#right shift
print(8>>2)

print((6+3)-(6-3))  # 9-3
