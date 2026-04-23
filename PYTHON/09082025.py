s = "naaveenns"
res = ""
i=0
while i < len(s):
    if s[i] == s[i+1]:
        res = res + "#"
        i+=2
    else:
        res = res + s[i]
        i+=i
        
print(res)
