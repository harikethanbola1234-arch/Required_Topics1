def sin(hari):
    n=hari
    summ=0
    while n>0:
        rem=n%10
        summ+=rem
        n//=10
    return summ


hari=4235
a=sin(hari)
while a>10:
    a=sin(a)
print(a)
