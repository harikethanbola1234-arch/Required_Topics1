hari='MIS?I?SIP?I'
vowels='AEIOUaeiou'
conso='BCDEFGHIJKLMNOPQRSTUVWXYZbcdefghijklmnopqrstuvwxyz'
hari=list(hari)
for i in range(len(hari)):
    if hari[i]=='?':
        if(hari[i-1] in vowels and hari[i+1] in vowels):
            hari[i]='A'
            continue
        elif(hari[i-1] in vowels and hari[i+1] in conso):
            hari[i]='B'
            continue
        elif(hari[i-1] in conso and hari[i+1] in vowels):
            hari[i]='C'
            continue
        else:
            hari[i]='D'
            continue
for i in hari:
    print(i,end=' ')