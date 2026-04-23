n = int(input())
size=2*n-1
for i in range(size):
    for j in range(size):
        val = min(i,j,size-i-1,size-j-1)
        print(val+1,end=' ')
    print()