'''a=list(map(int,input().split()))
l=a[0]
s=a[0]
for i in range(len(a)):
    if a[i]>l:
        l=a[i]
    elif a[i]<s:
        s=a[i]
print(l,s)

a=list(map(int,input().split()))
for i in range(len(a)-1,-1,-1):
    print(a[i],end=' ')

import collections
a=list(map(int,input().split()))
freq=collections.Counter(a)
print(freq)

a=list(map(int,input().split()))
for i in range(1,len(a)):
    if a[i]>a[i-1]:
        continue
    else:
        print("Array is not sorted")
        break
else:
    print("Array is sorted")

a=list(map(int,input().split()))
k=int(input())
k=k%len(a)
print(a[-k:]+a[:-k])    '''

a=list(map(int,input().split()))
m=max(a)
a.remove(m)
print(max(a))
