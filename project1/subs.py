#sub string,sub sequence,sub array,sub set
string="7793945523"
print(string)
print(string[1:4])  
#sub sequence
print(string)
s=string[::2]
print(s)
#sub array
arr=[7,7,9,3,9,4,5,5,2,3]
print
sub_arr=arr[1:6]
print(sub_arr)  
s1=set(arr)
print(s1)
# s2= set(map(int,for i in s1 if i%2==0))
s2 = {i for i in s1 if i % 2 != 0}
print(s2) 
arr1=[1,2,3,4]
for i in range(len(arr1)):
    for j in range(i,len(arr1)):
        print(arr1[i:j+1],end=" ")
    print()
str1="abcd"
for i in range(len(str1)):
    for j in range(i,len(str1)):
        print(str1[i:j+1],end=" ")
    print()
str2="abcd"
# for i in range(len(str2)):
#     for j in range(i,len(str2)):
str3=''
def ss(str2,ind,str3):
    if ind==len(str2):
        print(str3,end=" ")
        return
    ss(str2,ind+1,str3)
    ss(str2,ind+1,str3+str2[ind])
print("*",end="")
ss(str2,0,str3)
def subs(arr,ss,i):
    if i==len(arr):
        print(ss,end=" ")
        return
    subs(arr,ss+arr[i:i+1],i+1)
    subs(arr,ss,i+1)
print("\nSub Sequence")
subs(str2,"",0)
print()
subs("anas","",0)
s=[1,2,3,4,-5,-6,-7,-8,5,6,7,-28,2,-1,29,-2,-3,-4]
max_sum=-999999
cur_sum=0
start=0
end=0
cur_start=0
print()
print(s)
for i in range(len(s)):
    cur_sum+=s[i]
    if cur_sum>max_sum:
        max_sum=cur_sum
        start=cur_start
        end=i
    if cur_sum<0:
        cur_sum=0
        cur_start=i+1

print(max_sum,s[start:end+1])
s1=0
s=[i for i in s if i>0]
s1=sum(s)
print(s1,s)
str4="1233"
def subs1(arr,ss,i):
    if i==len(arr):
        print(ss,end=" ")
        return
    subs1(arr,ss+arr[i:i+1],i+1)
    subs1(arr,ss,i+1)
print("Sub Sequence")
subs1(str4,"",0)
print()

#print all subsets of a set 
def subsets(arr):
    result = []
    
    def backtrack(start, path):
        result.append(path)
        for i in range(start, len(arr)):
            backtrack(i + 1, path + [arr[i]])
    
    backtrack(0, [])
    return result
print(subsets([1, 2, 3]))  # Example usage
print(subsets(['a', 'b', 'c']))  # Example usage

def comm(arr1,arr2):
    result = []
    def backtrack(i, j, path):
        if i == len(arr1) or j == len(arr2):
            result.append(path)
            return
        if arr1[i] == arr2[j]:
            backtrack(i + 1, j + 1, path + [arr1[i]])
            
        else:
            backtrack(i + 1, j, path)
            backtrack(i, j + 1, path)
    backtrack(0, 0, [])
    return result
print(comm([1, 2, 3], [2, 3, 4])) 
print(comm(['a', 'b', 'c'], ['b', 'c', 'd']))
print(comm("abc","bcd"))

    