'''A = int(input("Enter the start of the range (A): "))
B = int(input("Enter the end of the range (B): "))

print(f"Perfect numbers between {A} and {B} are:")

for num in range(A, B + 1):
    if num == 1:
        continue
    
    sum_divisors = 0
    
    for i in range(1, num):
        if num % i == 0:
            sum_divisors += i
    
    if sum_divisors == num:
        print(num)'''

#Merge two sorted arrays into one sorted array in place (without extra space).

'''a=list(map(int,input().split()))
b=list(map(int,input().split()))
a.sort()
b.sort()
print(sorted(a+b))

#Find the maximum product of two integers in an array.

a=list(map(int,input().split()))
max=1
for i in range(len(a)):
    for j in range(i+1,len(a)):
        if a[i]*a[j]>max:
            max=a[i]*a[j]
print(max)

a = list(map(int, input().split()))
max_ending_here = max_so_far = a[0]

for x in a[1:]:
    max_ending_here = max(x, max_ending_here + x)
    max_so_far = max(max_so_far, max_ending_here)

print("Maximum subarray sum:", max_so_far)
'''
a = list(map(int, input().split()))
k = int(input())
k = k % len(a)
rotated = a[-k:] + a[:-k]
print("Rotated array:", rotated)
