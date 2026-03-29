import re
str="I am a good girl"
s="am a good girl"
# print(str.find(s))
def f(str,s):
    if s in str:
        return True
    return False
print(f(str,s))

str1="hi i am abdul"
str2="hello i am razzak"
c=[]
u=[]
word1=str1.split(" ")# hi i am abdul
word2=str2.split(" ")# hello i am razzak
for word in word1 + word2:
    if word in word1 and word in word2:
        if word not in c:
            c.append(word)
    else:
        if word not in u:
            u.append(word)
print("common words:",*c)
print("uncommon words:",*u)
# hi i am abdul
# hello i am razzak

# no of rotations to convert str1 to str2
def rotations(str1, str2):
    if len(str1) != len(str2):
        return -1
    temp = str1 + str1
    idx = temp.find(str2)
    if idx == -1 or idx >= len(str1):
        return -1
    return idx
print(rotations("abcd", "cdab"))
print(rotations("abcd", "acdb"))

#can a string formed using another string
def can_form(str1, str2):
    if len(str1) != len(str2):
        return False
    str1 = sorted(str1)
    str2 = sorted(str2)
    if str1 == str2:
        return True
    return False
print(can_form("abcd", "dacb"))
print(can_form("abcd", "abbd"))

str3="xyibcbefgxufBNAXCVUFG"
x=re.split("[aeiouAEIOU]",str3)
print("  ".join(x))
temp=''

for char in str3:
    if char in "aeiouAEIOU":
        if temp:
            print(temp,end=" ")
            temp=" "
    else:
        temp+=char
if temp:
    print(temp)
for i in str3:
    if i not in "aeiouAEIOU":
        print(i,end="")
    else:
        print(" ",end=" ")
print()
str4="hkjthjhgffc"
t=[]
r=[]
for i in str4:
    if i not in t:
        t.append(i)
    else:
        r.append(i)
print(*r)
d={}
for i in str4:
    if i not in d:
        d[i]=1
    else:
        d[i]+=1
print(d)

str5="hello i am abdul razzak "
s="abdul"

def subs(arr,ss,i):
    if i==len(arr):
        print(ss,end=" ")
        return
    subs(arr,ss+arr[i:i+1],i+1)
    subs(arr,ss,i+1)
print("Sub Sequence:")
# subs(str2,"",0)
subs("abcd","",0)

s1="abcdx"
s2='nmnabefcdgh'
s=""
for i in s2:
    if i in s1:
        s+=i
print("\n",s==s1)