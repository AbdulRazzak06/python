L=[6,1,5,3,7,4,5,2,1]
def stock(L):
    min=L[0]
    max=L[0]
    for i in range(1,len(L)):
        if L[i]<min:
            min=L[i]
        if L[i]>max:
            max=L[i]
    return max-min
print(stock(L))

#buy and sell 3 times print all profit seprately
def stock2(L):
    profit=[]
    for j in range(3):
        min=L[0]
        max=L[0]
        for i in range(1,len(L)):
            if L[i]<min:
                min=L[i]
            if L[i]>max:
                max=L[i]
        profit.append(max-min)
        L.remove(min)
        L.remove(max)
    return profit
print(stock2(L))

#print no if no number is bigger than it right side
a=[5,8,3,6,1,4,3,2]
def rightside(a):
    result=[]
    for i in range(len(a)):
        flag=True
        for j in range(i+1,len(a)):
            if a[j]>a[i]:
                flag=False
                break
        if flag:
            result.append(a[i])
    return result
print(rightside(a))

#print no if no number is bigger than it right side using one for loop
def rightside2(a):
    result=[]
    max=-1
    for i in range(len(a)-1,-1,-1):
        if a[i]>max:
            result.append(a[i])
            max=a[i]
    result.reverse()
    return result
print(rightside2(a))

#find which no is missing and which is repeating
b=[7,4,1,2,5,6,3,9]
def missing_repeating(b):
    n=len(b)
    total_sum=n*(n+1)//2
    actual_sum=sum(b)
    total_sum_sq=n*(n+1)*(2*n+1)//6
    actual_sum_sq=sum(x*x for x in b)
    diff=total_sum-actual_sum
    diff_sq=total_sum_sq-actual_sum_sq
    sum_=diff_sq//diff
    missing=(diff+sum_)//2
    repeating=(sum_-diff)//2
    return missing,repeating
print(missing_repeating(b))

#sort array sot it have negative & positive no side by side +ev,-ve,+ve,-ve
c=[-5,3,-2,4,1,-7,6,-3,2]
def sort(c):
    c.sort()
    result=[]
    i=0
    j=len(c)//2
    while i<len(c)//2 and j<len(c):
        result.append(c[j])
        result.append(c[i])
        i+=1
        j+=1
    while j<len(c):
        result.append(c[j])
        j+=1
    return result
print(sort(c))


