class A:
    varA="welcome to A"
class B:
    varB="wel to B"
class C(A,B):
    varc="wel to c"

c1=C()
print(c1.varc)
print(c1.varB)
print(c1.varA)