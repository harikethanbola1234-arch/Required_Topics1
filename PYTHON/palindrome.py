a=input("Enter a string: ")
b=""
c=len(a)
for i in range(c-1,-1,-1):
    b+=a[i]
if a==b:
    print("The string is a palindrome") 
else:
    print("The string is not a palindrome")