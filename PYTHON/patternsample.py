n = 5
num = 1
for i in range(1,n+1):
    a = []
    for j in range(i):
        a.append(num)
        num+=1
    if i%2 ==0:
        a.reverse()
    print(*a)
    #print(' '.join(map(str,a)))
'''

1
3 2
4 5 6
10 9 8 7'''
