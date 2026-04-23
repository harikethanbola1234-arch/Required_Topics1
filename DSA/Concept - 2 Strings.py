a=input()
print(a[::-1])#Slicing
for i in range(len(a)-1,-1,-1):
    print(a[i],end='')
    
print("\n-------------------------------------------------------------------")

a=input()
if a==a[::-1]:
    print("Yes")
else:
    print("No")

print("-------------------------------------------------------------------")

a=input().lower()
vowel=['a','e','i','o','u']
vo=co=0
for i in range(len(a)):
    if a[i] in vowel:
        vo+=1
    else:
        co+=1
print(f"Vowels = {vo},Consonants = {co}")

print("-------------------------------------------------------------------")

import collections
a=input()
freq=collections.Counter(a)
print(freq)

print("-------------------------------------------------------------------")


def anagram(a,b):
    return sorted(a)==sorted(b)
a=input()
b=input()
print(anagram(a,b))

print("-------------------------------------------------------------------")

import collections
a=input()
freq=collections.Counter(a)
for i in a:
    if freq[i]==1:
        print(i)
        break
