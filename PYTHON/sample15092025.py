'''n=input()
res=''
for i in n:
    if n.count(i)%2==0:
        continue
    else:
        if i not in res:
            res+=i
print(res)


n=input()
res=''
for i in n:
    if n.count(i)>1:
        continue
    else:
        res+=i
print(res)


n=input()
res=''
for i in n:
    if i not in res:
        res+=i
        res+=str(n.count(i))
print(res)'''


l=list(map(int,input().split()))
l1=[]
for i in l:
    if i!=0:
        l1.append(i)
l1.sort()
for i in range(l.count(0)):
    l1.append(0)
print(*l1)
