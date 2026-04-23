arr = list(map(int,input().split()))
target = int(input())
for i in arr:
    if i==target:
        print(f"Target {target} found at index {arr.index(target)}")
        break
else:
    print("Target Not Found")