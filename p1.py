a=121
if str(a)==str(a)[::-1]:
     print(a,"its palindrome")
else:
     print(a,"it's not plaindrome")

positive = []
negative = []
zero = []  

num= list(range(-25,26))

for i in num:
    if i > 0:
        positive.append(i)
    elif i < 0:
        negative.append(i)
    else: 
         zero.append(i)

print ("positive",positive)
print ("negative",negative)
print ("zero",zero)
 
