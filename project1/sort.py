def bubble(arr):
    n=len(arr)
    for i in range(n):
        for j in range(1,n-i):
            if arr[j]<arr[j-1]:
                arr[j],arr[j-1]=arr[j-1],arr[j]
    return arr
arr=[4,3,6,3,8,1,9]
print("Unsorted array:", *arr)
print("Bubble Sort Sorted array:  ", *bubble(arr))

def mergesort(arr):
    if len(arr)==1:
        return arr
    m=len(arr)//2
    l=mergesort(arr[:m])
    r=mergesort(arr[m:])
    return merge(l,r)
def merge(l,r):
    j=0
    i=0
    res=[]
    while i<len(l) and j<len(r):
        if l[i]<r[j]:
            res.append(l[i])
            i+=1
        else:
            res.append(r[j])
            j+=1
    while i<len(l):
        res.append(l[i])
        i+=1
    while j<len(r):
        res.append(r[j])
        j+=1
    # res.extend(l[i:])
    # res.extend(r[j:])
    return res
arr=[38,27,43,3,9,82,9]
print("\nUnsorted array:",*arr)
sorted_arr=mergesort(arr)
print("Merge Sort Sorted array:",*sorted_arr)


def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr
arr = [64, 25, 12, 22, 11]
print("\nUnsorted array:", *arr)
print("Selection Sort Sorted array:  ", *selection_sort(arr))

def insertion(arr):
    n=len(arr)
    for i in range(1,n):
        key=arr[i]
        j=i-1
        while j>=0 and arr[j]>key:
            arr[j+1]=arr[j]
            j-=1
        arr[j+1]=key
    return arr
arr2=[12,11,13,5,6]
print("\nUnsorted array:",*arr2)
print("Insertion Sort Sorted array:  ",*insertion(arr2))
def shell(arr):
    n=len(arr)
    gap=n//2
    while gap>0:
        for i in range(gap,n):
            temp=arr[i]
            j=i
            while j>=gap and arr[j-gap]>temp:
                arr[j]=arr[j-gap]
                j-=gap
            arr[j]=temp
        gap//=2
    return arr
arr3=[12,34,54,2,3]
print("\nUnsorted array:",*arr3)
print("Shell Sort Sorted array:  ",*shell(arr3))

def heapify(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2
    if left < n and arr[left] > arr[largest]:
        largest = left
    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)
def heap_sort(arr):
    n = len(arr)

    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]  # swap
        heapify(arr, i, 0)

arr =[5,7,3,9,1,6,8,2,4]
print("\nUnsorted array:",* arr)
heap_sort(arr)
print("Heap Sort Sorted array is",* arr)

def quicksort(arr):
    if len(arr)<=1:
        return arr
    pivot=arr[len(arr)//2]
    left=[x for x in arr if x<pivot]
    middle=[x for x in arr if x==pivot]
    right=[x for x in arr if x>pivot]
    return quicksort(left)+middle+quicksort(right)
arr=[3,6,8,10,1,2,1]
print("\nUnsorted array:",*arr)
print("Quick Sort Sorted array:  ",*quicksort(arr))

