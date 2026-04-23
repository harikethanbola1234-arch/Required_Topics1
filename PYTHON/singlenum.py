def sin(hari):
    n=hari
    summ=0
    while n>0:
        rem=n%10
        summ+=rem
        n//=10
    return summ


hari=4235463278565
a=sin(hari)
while a>10:
    a=sin(a)
print(a)