n=int(input())
'''
print("-------------Square Hollow Pattern------------------------")
for i in range(1,n+1):
    for j in range(1,n+1):
        if i==n or j==1 or j==n or i==1:
            print('* ',end='')
        else:
            print('  ',end='')
    print()

print("-------------Number Triangular------------------------")
for i in range(1,n+1):
    for j in range(n-i):
        print(' ',end='')
    for j in range(1,i+1):
        print(i,end=' ')
    print()

print("-------------Number Increasing Pyramid------------------------")
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=' ')
    print()

print("-------------Number Increasing Reverse Pyramid------------------------")
for i in range(n,0,-1):
    for j in range(1,i+1):
        print(j,end=' ')
    print()

print("-------------Number Changing Pyramid------------------------")
k=1
for i in range(1,n+1):
    for j in range(1,i+1):
        print(k,end=' ')
        k+=1
    print()

print("-------------Zero-One Triangle------------------------")
for i in range(1,n+1):
    for j in range(1,i+1):
        if (i+j)%2==0:
            print('1',end=' ')
        else:
            print('0',end=' ')
    print()

print("-------------Palindrome Triangular------------------------")
for i in range(1,n+1):
    for j in range(n-i):
        print(' ',end='')
    for j in range(i,0,-1):
        print(j,end='')
    for j in range(2,i+1):
        print(j,end='')
    print()

print("-------------Rhombus Pattern------------------------")
for i in range(1,n+1):
    for j in range(1,i+1):
        print(' ',end='')
    for j in range(1,n+1):
        print('*',end=' ')
    print()

print("-------------Diamond Pattern------------------------")
for i in range(1,n+1):
    for j in range(n-i):
        print(' ',end='')
    for j in range(1,i+1):
        print('*',end=' ')
    print()
for i in range(n-1,0,-1):
    for j in range(n-i):
        print(' ',end='')
    for j in range(1,i+1):
        print('*',end=' ')
    print()


print("-------------Butterfly Star Pattern------------------------")
for i in range(1,n+1):
    for j in range(1,i+1):
        print('*',end='')
    for j in range(1,2*(n-i)+1):
        print(' ',end='')
    for j in range(1,i+1):
        print('*',end='')
    print()
for i in range(n,0,-1):
    for j in range(1,i+1):
        print('*',end='')
    for j in range(1,2*(n-i)+1):
        print(' ',end='')
    for j in range(1,i+1):
        print('*',end='')
    print()

print("-------------Square Fill Pattern------------------------")
for i in range(1,n+1):
    for j in range(1,n+1):
        print('*',end=' ')
    print()

print("-------------Right Half Pyramid------------------------")
for i in range(1,n+1):
    for j in range(1,i+1):
        print('*',end=' ')
    print()
print("-------------Reverse Right Half Pyramid------------------------")
for i in range(n,0,-1):
    for j in range(1,i+1):
        print('*',end=' ')
    print()
print("-------------Left Half Pyramid------------------------")
for i in range(1,n+1):
    for j in range(n-i):
        print('  ',end='')
    for j in range(1,i+1):
        print('*',end=' ')
    print()
print("-------------Reverse Left Half Pyramid------------------------")
for i in range(n,0,-1):
    for j in range(n-i):
        print('  ',end='')
    for j in range(1,i+1):
        print('*',end=' ')
    print()
print("-------------K Pattern------------------------")
for i in range(n,0,-1):
    for j in range(1,i+1):
        print('*',end=' ')
    print()
for i in range(2,n+1):
    for j in range(1,i+1):
        print('*',end=' ')
    print()
print("-------------Triangle Star Pattern------------------------")
for i in range(1,n+1):
    for j in range(n-i):
        print(' ',end='')
    for j in range(1,i+1):
        print('*',end=' ')
    print()
print("-------------Reverse Number Triangle Pattern------------------------")
k=1
for i in range(n,0,-1):
    temp=k
    for j in range(n-i):
        print(' ',end='')
    for j in range(1,i+1):
        print(temp,end=' ')
        temp+=1
    k+=1
    print()
print("-------------Mirror Image Triangle Pattern------------------------")
k=1
for i in range(n,0,-1):
    temp=k
    for j in range(n-i):
        print(' ',end='')
    for j in range(1,i+1):
        print(temp,end=' ')
        temp+=1
    k+=1
    print()
k=n-1
for i in range(2,n+1):
    temp=k
    for j in range(n-i):
        print(' ',end='')
    for j in range(1,i+1):
        print(temp,end=' ')
        temp+=1
    k-=1
    print()
print("-------------Hollow Triangle Pattern------------------------")
for i in range(1,n+1):
    for j in range(n-i):
        print(' ',end='')
    for j in range(1,i+1):
        if  i==n or j==1 or j==i:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()
print("-------------Hollow Reverse Triangle Pattern------------------------")
for i in range(n,0,-1):
    for j in range(n-i):
        print(' ',end='')
    for j in range(1,i+1):
        if  i==n or j==1 or j==i:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()
print("-------------Hollow Diamond Pyramid------------------------")
for i in range(1,n+1):
    for j in range(n-i):
        print(' ',end='')
    for j in range(1,i+1):
        if  j==1 or j==i:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()
for i in range(n-1,0,-1):
    for j in range(n-i):
        print(' ',end='')
    for j in range(1,i+1):
        if  j==1 or j==i:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()
print("-------------Hollow Hourglass Pattern------------------------")
for i in range(n,0,-1):
    for j in range(n-i):
        print(' ',end='')
    for j in range(1,i+1):
        if  i==n or j==1 or j==i:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()
for i in range(2,n+1):
    for j in range(n-i):
        print(' ',end='')
    for j in range(1,i+1):
        if  i==n or j==1 or j==i:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()
print("-------------Pascal's Triangle------------------------")
for i in range(n):
    for j in range(n - i):
        print(" ", end="")
    
    c = 1
    for j in range(i + 1):
        print(c, end=" ")
        c = c * (i - j) // (j + 1)
    print()

import math
for i in range(n):
    for j in range(n-i):
        print(' ',end='')
    val=1
    for j in range(i+1):
        val=math.factorial(i)//(math.factorial(j)*math.factorial(i-j))
        print(val,end=' ')
    print()
print("-------------Right Pascal's Triangle------------------------")
for i in range(1,n++1):
    for j in range(1,i+1):
        print('*',end='')
    print()
for i in range(n-1,0,-1):
    for j in range(1,i+1):
        print('*',end='')
    print()'''

for i in range(1,n+1):
    for j in range(1,i+1):
        print('*',end=' ')
    print()


for i in range(n,0,-1):
    for j in range(1,i+1):
        print('*',end=' ')
    print()

for i in range(1,n+1):
    for j in range(n-i):
        print(' ',end='')
    for j in range(1,i+1):
        print('*',end=' ')
    print()

for i in range(1,n+1):
    for j in range(1,n+1):
        if i==1 or i==n or j==1 or j==n:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

for i in range(1,n+1):
    for j in range(1,n+1):
        print('*',end=' ')
    print()

for i in range(1,n+1):
    for j in range(1,i+1):
        print('*',end=' ')
    print()
for i in range(n-1,0,-1):
    for j in range(1,i+1):
        print('*',end=' ')
    print()

for i in range(1,n+1):
    for j in range(n-i):
        print(' ',end='')
    for j in range(1,i+1):
        print('*',end='')
    print()
for i in range(n-1,0,-1):
    for j in range(n-i):
        print(' ',end='')
    for j in range(1,i+1):
        print('*',end='')
    print()

for i in range(n,0,-1):
    for j in range(n-i):
        print(' ',end='')
    for j in range(1,i+1):
        print('*',end=' ')
    print()
for i in range(1,n+1):
    for j in range(n-i):
        print(' ',end='')
    for j in range(1,i+1):
        print('*',end=' ')
    print()
print("------------------------------------------------")    
for i in range(n,0,-1):
    for j in range(n-i):
        print('*',end='')
    for j in range(1,i+1):
        print(' ',end=' ')
    print()
print("------------------------------------------------") 
for i in range(1,n+1):
    for j in range(n-i):
        print(' ',end='')
    for j in range(1,i+1):
        if j==1 or j==i:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()
for i in range(n-1,0,-1):
    for j in range(n-i):
        print(' ',end='')
    for j in range(1,i+1):
        if j==1 or j==i:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()
