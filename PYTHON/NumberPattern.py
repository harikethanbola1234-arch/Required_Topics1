n = int(input())
for i in range(1,n+1):
    k = ord('A')
    for j in range(1,i+1):
        print(chr(k),end=' ')
        k+=1
    print()