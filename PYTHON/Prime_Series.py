def prim(i):
    if i<2:
        return 0
    for j in range(2,int(i**0.5)+1):
        if i%j==0:
            return 0
    return 1
    

start,end=map(int,input("Enter Start and end : ").split())
for i in range(start,end+1):
    if prim(i):
        print(i,end=' ')