a=[80,50,90,70,50]
b=[2,3,4,1,0]
'''dicti = dict(zip(b,a))
dictio = sorted(dicti)
for i in dictio:
    print(dicti[i],end=' ')
'''
res = [0]*len(a)
for i in range(len(a)):
    res[b[i]] = a[i]
print(res)