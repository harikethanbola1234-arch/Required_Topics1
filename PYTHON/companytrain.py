'''from collections import Counter
a=[10,20,10,30,40,50,50,40]
d = {}
for i in a:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
res=[]
for i in a:
    if d[i]>1 and i not in res:
        res.append(i)
print(res)
res=[]
freq = Counter(a)
for i in freq:
    if freq[i]>1 and i not in res:
        res.append(i)
print(res)



for _ in iter(int, 1):
    print("Infinite loop using for")


import gc

class MyClass:
    def __str__(self):
        print("Object destroyed")
        return "HEY I am Working"

obj = MyClass()
print(obj)  # automatically triggers garbage collection
gc.collect()

class Banking:
	# Class Variable
	nameOfBank = "SBI"
	def __init__(self,accountName,balance):
		self.accountName = accountName
		self.balance = balance
	# instance Method
	def details(self):
		print(f"Account Name : {self.accountName}  Balance : {self.balance}")
	# Class Method
	@classmethod
	def change(cls,new_name):
		cls.nameOfBank = new_name
	@staticmethod
	def show():
		print(f"This is the Safest Bank u can Believe "+Banking.nameOfBank)


obj = Banking("Hari Kethan Bola",425000)
obj.details()
Banking.change("UNION")
Banking.show()
'''

n = int(input())

for i in range(1, n+1):
    # Print leading spaces
    print(' ' * (n - i), end='')
    # Print increasing letters
    for j in range(65, 65 + i):
        print(chr(j), end='')
    # Print decreasing letters
    for j in range(65 + i - 2, 64, -1):
        print(chr(j), end='')
    print()

for i in range(n-1,-1,-1):
    # Print leading spaces
    print(' ' * (n - i), end='')
    # Print increasing letters
    for j in range(65, 65 + i):
        print(chr(j), end='')
    # Print decreasing letters
    for j in range(65 + i - 2, 64, -1):
        print(chr(j), end='')
    print()
