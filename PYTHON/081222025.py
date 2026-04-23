'''from collections import Counter
inp = input()
k = Counter(inp)
for char, count in k.items():
    print(char, ":", count,end=' ')
'''

'''inp = list(map(int,input().split()))
sorted(inp)
print(inp[len(inp)-2])
sorted(inp)
a = min(inp)
for i in inp:
    if a==i:
        a+=1
        continue
    else:
        print(a)
        break'''

inp1 = input()
inp2 = input()
if sorted(inp1) == sorted(inp2):
    print(True)
else:
    print(False)
    
