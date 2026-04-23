'''n=int(input())
for i in range(0,n):
    for j in range(0,n):
        print("*",end=' ')
    print()
*****
*****
*****
*****
*****


n=int(input())
for i in range(0,n):
    for j in range(0,n):
        if i==0 or j==0 or i==n-1 or j==n-1:
            print("*",end='')
        else:
            print(" ",end='')
    print()
*****
*   *
*   *
*   *
*****

n=int(input())
for i in range(1,n+1):
    for j in range(1,i+1):
        print("*",end='')
    print()
*
**
***
****
*****

n=int(input())
for i in range(n,0,-1):
    for j in range(1,i+1):
        print("*",end='')
    print()

*****
****
***
**
*


n=int(input())
for i in range(1,n+1):
    for j in range(0,n-i):
        print(" ",end='')
    for j in range(0,i):
        print("*",end='')
    print()
    
    *
   **
  ***
 ****
*****


n = int(input())
for i in range(n):
    for j in range(n-i):
        print(" ",end='')
    for j in range(2*i-1):
        print("*",end='')
    print()
    *    
   ***   
  *****  
 ******* 
*********

n = int(input())
for i in range(n-1,-1,-1):
    for j in range(n-i-1):
        print(" ",end='')
    for j in range(2*i+1):
        print("*",end='')
    print()     
*********
 ******* 
  *****  
   ***   
    *    


n=int(input())
for i in range(n):
    for j in range(n-i-1):
        print(" ",end='')
    for j in range(2*i+1):
        print("*",end='')
    print()
for i in range(n-2,-1,-1):
    for j in range(n-i-1):
        print(" ",end='')
    for j in range(2*i+1):
        print("*",end='')
    print()

    *    
   ***   
  *****  
 ******* 
*********
 ******* 
  *****  
   ***   
    *    

n=int(input())
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end='')
    for j in range(2*i-1):
        if i==n or j==0 or j==2*i-2:
            print("*",end='')
        else:
            print(" ",end='')
        #print("*",end='')
    print()
            
    *    
   * *   
  *   *  
 *     * 
*********


n=int(input())
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end='')
    for j in range(2*i-1):
        if j==0 or j==2*i-2:
            print("*",end='')
        else:
            print(" ",end='')
    print()
for i in range(n-1,-1,-1):
    for j in range(n-i):
        print(" ",end='')
    for j in range(2*i-1):
        if j==0 or j==2*i-2:
            print("*",end='')
        else:
            print(" ",end='')
    print()

    *    
   * *   
  *   *  
 *     * 
*       *
 *     * 
  *   *  
   * *   
    *    


n=int(input())
for i in range(n):
    for j in range(1,n+1):
        print(j,end='')
    print()
12345
12345
12345
12345
12345


n=int(input())
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end='')
    print()
1
12
123
1234
12345

n=int(input())
for i in range(n,0,-1):
    for j in range(1,i+1):
        print(j,end='')
    print()
12345
1234
123
12
1

n=int(input())
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end='')
    for j in range(1,i+1):
        print(j,end='')
    print()
    1
   12
  123
 1234
12345


n=int(input())
for i in range(1,n+1):
    k=1
    for j in range(n-i):
        print(" ",end='')
    for j in range(2*i-1):
        if j<i:
            print(k,end='')
            k+=1
        else:
            print(k-2,end='')
            k-=1  
    print()
    1
   121
  12321
 1234321
123454321

n=int(input())
for i in range(n,0,-1):
    k=1
    for j in range(n-i):
        print(" ",end='')
    for j in range(2*i-1):
        if j<i:
            print(k,end='')
            k+=1
        else:
            print(k-2,end='')
            k-=1  
    print()
123454321
 1234321
  12321
   121
    1

n=int(input())
for i in range(1,n+1):
    k=1
    for j in range(n-i):
        print(" ",end='')
    for j in range(2*i-1):
        if j<i:
            print(k,end='')
            k+=1
        else:
            print(k-2,end='')
            k-=1  
    print()
for i in range(n-1,-1,-1):
    k=1
    for j in range(n-i):
        print(" ",end='')
    for j in range(2*i-1):
        if j<i:
            print(k,end='')
            k+=1
        else:
            print(k-2,end='')
            k-=1  
    print()
    1
   121
  12321
 1234321
123454321
 1234321
  12321
   121
    1


n = int(input())

for i in range(1, n+1):
    k = 1
    for j in range(n-i):
        print(" ", end='')
    for j in range(2*i-1):
        if j == 0 or j == 2*i-2 or i == n:
            print(k, end='')
            if j < i-1:
                k += 1
            else:
                k -= 1
        else:
            print(" ", end='')
            if j < i-1:
                k += 1
            else:
                k -= 1
    print()

for i in range(n-1, 0, -1):
    k = 1
    for j in range(n-i):
        print(" ", end='')
    for j in range(2*i-1):
        if j == 0 or j == 2*i-2:
            print(k, end='')
            if j < i-1:
                k += 1
            else:
                k -= 1
        else:
            print(" ", end='')
            if j < i-1:
                k += 1
            else:
                k -= 1
    print()

    1
   1 1
  1   1
 1     1
123454321
 1     1
  1   1
   1 1
    1

n=int(input())
for i in range(1,n+1):
    k=1
    for j in range(n-i):
        print(" ",end='')
    for j in range(2*i-1):
        if j<i:
            print(k,end='')
            k+=1
        else:
            print(k-2,end='')
            k-=1
    print()
for i in range(n-1,0,-1):
    k=1
    for j in range(n-i):
        print(" ",end='')
    for j in range(2*i-1):
        if j<i:
            print(k,end='')
            k+=1
        else:
            print(k-2,end='')
            k-=1
    print()
for i in range(1,n+1):
    k=1
    for j in range(n-i):
        print(" ",end='')
    for j in range(2*i-1):
        if j<i:
            print(k,end='')
            k+=1
        else:
            print(k-2,end='')
            k-=1
    print()
for i in range(n-1,0,-1):
    k=1
    for j in range(n-i):
        print(" ",end='')
    for j in range(2*i-1):
        if j<i:
            print(k,end='')
            k+=1
        else:
            print(k-2,end='')
            k-=1
    print()
    1
   121
  12321
 1234321
123454321
 1234321
  12321
   121
    1
    1
   121
  12321
 1234321
123454321
 1234321
  12321
   121
    1


n=int(input())
for i in range(n,0,-1):
    for j in range(1,i+1):
        print(j,end='')
    print()
for i in range(2,n+1):
    for j in range(1,i+1):
        print(j,end='')
    print()

12345
1234
123
12
1
12
123
1234
12345

n=int(input())
for i in range(n,0,-1):
    k=1
    for j in range(n-i):
        print(" ",end='')
    for j in range(2*i-1):
        if j<i:
            print(k,end='')
            k+=1
        else:
            print(k-2,end='')
            k-=1
    print()
for i in range(2,n+1):
    k=1
    for j in range(n-i):
        print(" ",end='')
    for j in range(2*i-1):
        if j<i:
            print(k,end='')
            k+=1
        else:
            print(k-2,end='')
            k-=1
    print()
123454321
 1234321
  12321
   121
    1
   121
  12321
 1234321
123454321


n=int(input())
for i in range(n,0,-1):
    k=1
    for j in range(n-i):
        print(" ",end='')
    for j in range(2*i-1):
        if j<i:
            print(k,end='')
            k+=1
        else:
            print(k-2,end='')
            k-=1
    print()
for i in range(2,n+1):
    k=1
    for j in range(n-i):
        print(" ",end='')
    for j in range(2*i-1):
        if j<i:
            print(k,end='')
            k+=1
        else:
            print(k-2,end='')
            k-=1
    print()
for i in range(n-1,0,-1):
    k=1
    for j in range(n-i):
        print(" ",end='')
    for j in range(2*i-1):
        if j<i:
            print(k,end='')
            k+=1
        else:
            print(k-2,end='')
            k-=1
    print()
123454321
 1234321
  12321
   121
    1
   121
  12321
 1234321
123454321
 1234321
  12321
   121
    1


n=int(input())
for i in range(n):
    for j in range(n-i):
        print(" ",end='')
    num=1
    for j in range(i+1):
        print(num,end=' ')
        num=num*(i-j)//(j+1)
    print()
     1 
    1 1 
   1 2 1 
  1 3 3 1 
 1 4 6 4 1 

n=int(input())
k=1
for i in range(1,n+1):
    for j in range(1,i+1):
       print(k,end=' ')
       k+=1
    print()
1 
2 3 
4 5 6 
7 8 9 10 
11 12 13 14 15 

n=int(input())
k=1
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end='')
    for j in range(1,i+1):
        print(k,end=' ')
        k+=1
    print()
        1
      2 3
    4 5 6
  7 8 9 10
11 12 13 14 15

n=int(input())
k=n*(n+1)//2
for i in range(n,0,-1):
    for j in range(n-i):
        print(" ",end='')
    for j in range(1,i+1):
        print(k-i+j,end=' ')
    k-=i
    print()
11 12 13 14 15 
 7 8 9 10 
  4 5 6 
   2 3 
    1

n=int(input())
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end='')
    for j in range(1,i+1):
        if j==1 or j==i or i==n:
            print(1,end=' ')
        else:
            print(" ",end=' ')
    print()
    1 
   1 1 
  1   1 
 1     1 
1 1 1 1 1 


n=5
for i in range(n,-1,-1):
    print("*"*i)
*****
****
***
**
*


n=5
for i in range(n,-1,-1):
    for j in range(1,i+1):
        print(j,end='')
    print()
12345
1234
123
12
1

n=5
for i in range(n,0,-1):
    for j in range(i):
        print(chr(65+j),end='')
    print()
ABCDE
ABCD
ABC
AB
A
    
n=5
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end='')
    print()
1
12
123
1234
12345

n=5
word="XYZYX"
for i in range(n):
    print(word[i:])
XYZYX
YZYX
ZYX
YX
X

n=5
word="XYZYX"
for i in range(n):
    for j in range(i,n):
        print(word[j],end='')
    print()
XYZYX
YZYX
ZYX
YX
X



a=list(map(int,input().split(",")))
for i in range(len(a)-1,-1,-1):
    print(a[i],end=' ')

k=1
n=5
for i in range(1,n+1):
    for j in range(1,i+1):
        print(k,end=' ')
        k+=1
    print()

n = 5
for i in range(1, n+1):
    k = 1
    for j in range(1, i+1):
        if j < i:
            print(k, end='')
            k += 1
        else:
            print(k-1, end='')
    print()
    
n=5
for i in range(1,n+1):
    k=1
    for j in range(n-i):
        print(" ",end='')
    for j in range(2*i-1):
        if j<i:
            print(k,end='')
            k+=1
        else:
            print(k-1,end='')
            k-=1
    print()
    
n=5
for i in range(1,n+1):
    for j in range(1,i+1):
        print(chr(64+j),end='')
        k+=1
    print()
    
n=5
for i in range(1,n+1):
    k=1
    for j in range(n-i):
        print(" ",end='')
    for j in range(2*i-1):
        if j<i:
            print(chr(64+k),end='')
            k+=1
        else:
            print(chr(64+k-2),end='')
            k-=1            
    print()

n=5
for i in range(n,-1,-1):
    for j in range(1,i+1):
        print(chr(64+j),end='')
    print()

# 1. Print numbers from 1 to n
n = 5
for i in range(1, n+1):
    print(i, end=" ")
print()

# 2. Print n natural numbers in reverse
for i in range(n, 0, -1):
    print(i, end=" ")
print()

# 3. Simple star square
for i in range(n):
    print("* " * n)

# 4. Right angled triangle
for i in range(1, n+1):
    print("* " * i)

# 5. Inverted right triangle
for i in range(n, 0, -1):
    print("* " * i)

# 6. Pyramid
for i in range(1, n+1):
    print(" " * (n-i) + "* " * i)

# 7. Diamond
for i in range(1, n+1):
    print(" " * (n-i) + "* " * (2*i-1))
for i in range(n-1, 0, -1):
    print(" " * (n-i) + "* " * (2*i-1))

# 8. Number triangle
for i in range(1, n+1):
    print(" ".join(str(j) for j in range(1, i+1)))

# 9. Floyd’s Triangle
num = 1
for i in range(1, n+1):
    row = []
    for j in range(i):
        row.append(str(num))
        num += 1
    print(" ".join(row))

# 10. Pascal’s Triangle
from math import comb
for i in range(n):
    print(" " * (n-i), end="")
    print(" ".join(str(comb(i, j)) for j in range(i+1)))



n=int(input())
for i in range(n):
    num=1
    for j in range(i+1):
        print(num,end=' ')
        num=num*(i-j)//(j+1)
    print()
'''

n=5
for i in range(1,n+1):
    for j in range(1,n-i+1):
        print(" ",end='')
    for j in range(0,2*i-1):
        if j==0 or j==2*i-2:
            print("*",end='')
        else:
            print(" ",end='')
    print()
n=5
for i in range(n-1,-1,-1):
    for j in range(1,n-i+1):
        print(" ",end='')
    for j in range(0,2*i-1):
        if j==0 or j==2*i-2:
            print("*",end='')
        else:
            print(" ",end='')
    print()
