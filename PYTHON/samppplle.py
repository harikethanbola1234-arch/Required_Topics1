word=input()
lis="abcdefghijklmnopqrstuvwxyz"
lis1="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
out=''
b=0
for i in word:
    if i>='a' and i<='z':
        b=0
        for j in lis:
            b+=1
            if i==j:
                ans=b
        out+=str(ans)
    elif i>='A' and i<='Z':
        b=26
        for j in lis:
            b+=1
            if i==j:
                ans=b
        out+=str(ans)
            
    elif i>='0' and i<='9':
        out+='*'
    else:
        out+=i
print(out)
