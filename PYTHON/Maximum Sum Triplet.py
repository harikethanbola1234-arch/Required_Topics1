'''# METHOD - 1
nums=list(map(int,input().split(",")))
data = []
for i in range(len(nums)):
    for j in range(i+1,len(nums)):
        for k in range(j+1,len(nums)):
            if nums[i]<=nums[j]<=nums[k]:
                data.append(nums[i]+nums[j]+nums[k])
print(max(data))

# METHOD - 2
nums=list(map(int,input().split(",")))
n = len(nums)
sums = []
for i in range(n):
    total = 0
    for j in range(3):
        num = i + j
        if num >= n:
            num = num - n
        total += nums[num]
    sums.append(total)
print(max(sums))
'''

n = int(input())
for i in range(n):
    for j in range(n):
        if j == i and j==n-i-1:
            print("*",end="")
        else:
            print(" ",end="")
    print()
