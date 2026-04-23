'''#Fibonaccci Series
n= int(input())
a = 0
b = 1
for _ in range(n):
    print(a,end=" ")
    a,b = b,a+b
    


# Palindrome
n = input()
if n == n[::-1]:
    print("Palindrome")
else:
    print("NOT Palindrome")


#Leap Year
year = int(input())
if ((year%4==0 and year%100!=0) or ( year %400==0 and year%100 ==0)):
    print("Leap Year")
else:
    print("Not Leap Year")

# factorial

def fact(n):
    if n==0 or n ==1:
        return 1
    else:
        return n*fact(n-1)
n = int(input())
print(fact(n))

#GCD

def gcd(a,b):
    if b == 0:
        return a
    return gcd(b,a%b)

a,b = int(input()),int(input())
print(gcd(a,b))

# Perfect Square

import math
n = int(input())
root = int(math.sqrt(n))
if root * root == n:
    print(n, "is a Perfect Square")
else:
    print(n, "is NOT a Perfect Square")


#Perfect Number
n = int(input())

sum_div = 0
for i in range(1, n):
    if n % i == 0:
        sum_div += i

if sum_div == n:
    print(n, "is a Perfect Number")
else:
    print(n, "is NOT a Perfect Number")


#Armstrong
num = int(input())
temp = str(num)
powe = len(temp)
sumi = 0
for i in temp:
    sumi = sumi + int(i)**powe
if(num == sumi):
    print("Armstrong")
else:
    print("Not Armstrong")
'''
