str1="this is double quotes"
str2='single quotes'
str3=""" triple quotes"""

print(str1)
print(str2)
print(str3)

str4="This is diya. \n Fom MMCOE."   #next line
print(str4)
str5="this is shreya.\tFrom pvpcoa."  #spacing
print(str5)

#concatenation
str6="My college"
str7=" is great"
print(str6+str7)

print("length of string 6 is:",len(str6))  #includes space also
#print(len(str6))

final_str=str6+" "+str7
print(final_str)
print(len(final_str))


str11="apnaa_college"
ch=str11[0]
print(ch)
print(str11[2])
print(str11[4])

print(str11[0:4])
print(str11[5:len(str11)])
print(str11[6:])
print(str11[:6])

str10="apple"
print(str10[-5:-1])