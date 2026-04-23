'''a = int(input())
l = []
for _ in range(a):
    b, c = map(int, input().split())
    l.append(f"[{b},{c}]")  # store as string

print("[" + ",".join(l) + "]")
'''

'''l = [1,1,2,3,4,4,5]
#s = {}
s = set(l)
print(s)
'''


l1 = list(map(str,input().split()))
one = "".join(l1)
l2 = list(map(str,input().split()))
two= "".join(l2)
res = int(one)+int(two)
res = str(res)
new = res[::-1]
ans = list(map(int,new))
print(ans)
