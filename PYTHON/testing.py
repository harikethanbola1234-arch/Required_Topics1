'''a = [4, 5, 8, 2]
b = [3, 6, 7, 1]
a.sort()
b.sort()
c = []
i, j = 0, 0
while i < len(a) and j < len(b):
    if a[i] < b[j]:
        c.append(a[i])
        i += 1
    else:
        c.append(b[j])
        j += 1
while i < len(a):
    c.append(a[i])
    i += 1

while j < len(b):
    c.append(b[j])
    j += 1
print(c)
'''

'''a=[5,9,2]
b=[1,3,6]
c=''.join(map(str,a))
d=''.join(map(str,b))
e=int(c)+int(d)
e=str(e)
e=e[::-1]
res=[]
for i in e:
    res.append(int(i))
print(res)
print(c)
a.extend(b)
a.sort()
print(a)



a="Abc !!!!!!!!!!Dma zTHgsZZZZZZZZZa"
b=''
for i in a:
    if i=='z':
        b+='a'
        continue
    if i=='Z':
        b+='A'
        continue
    if i.isalpha():
        b+=chr(ord(i)+1)
    else:
        b+=i
print(b)
'''

A="A man, a plan, a canal: Panama"
res=''
for i in A:
    if i.isalpha():
        res+=i
res=res.lower()
print(A,res,sep="\n")
if res==res[::-1]:
    print(1)
else:
    print(0)
