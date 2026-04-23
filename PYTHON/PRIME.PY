a=input("Enter a number: ")
b=int(a)
c=0
for i in range(1,b+1):
    if b%i==0:
        c+=1
if c==2:
    print("The number is prime")
else:
    print("The number is not prime")