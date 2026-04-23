'''#Stack Representation Using Classes

class Stack:
    def __init__(self):
        self.item=[]
    def push(self,item):
        self.item.append(item)
    def pop(self):
        self.item.pop()
    def peek(self):
        if not self.isempty():
            return self.item[-1]
        return "EMPTY"
    def isempty(self):
        return len(self.item)==0
    def display(self):
        return self.item

obj=Stack()
while(1):
    print("1.PUSH\n2.POP\n3.PEEK\n4.DISPLAY")
    inp=int(input())
    if inp == 1:
        app = int(input())
        obj.push(app)
    elif inp == 2:
        obj.pop()
    elif inp == 3:
        print(obj.peek())
    elif inp == 4:
        print(obj.display())
    if obj.isempty():
        break

# Stack Representation Using Classes

class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            self.items.pop()
        else:
            print("⚠ Stack Underflow - Nothing to pop!")

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return "⚠ Stack is Empty!"

    def is_empty(self):
        return len(self.items) == 0

    def display(self):
        if not self.is_empty():
            print("Stack:", self.items)
        else:
            print("⚠ Stack is Empty!")


# Interactive Menu
obj = Stack()

while True:
    print("\n--- STACK OPERATIONS ---")
    print("1. PUSH")
    print("2. POP")
    print("3. PEEK")
    print("4. DISPLAY")
    print("5. EXIT")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        value = int(input("Enter value to push: "))
        obj.push(value)
    elif choice == 2:
        obj.pop()
    elif choice == 3:
        print("Top Element:", obj.peek())
    elif choice == 4:
        obj.display()
    elif choice == 5:
        print("Exiting program.")
        break
    else:
        print("Invalid choice! Try again.")


#Reverse
a=input()
stack=[]
revr=''
for i in a:
    stack.append(i)
for _ in range(len(a)):
    revr+=stack[-1]
    stack.pop()
print(revr)

#Balanced Parenthesis
a=input()
stack=[]
pairs=['()','{}','[]']
for i in a:
    if stack and (stack[-1]+i) in pairs:
        stack.pop()
    else:
        stack.append(i)
if len(stack)==0:
    print("Balanced")
else:
    print("UnBalanced")

# Postfix Expression

a = input()
stack = []
for i in a:
    if i.isdigit():
        stack.append(int(i))
    elif i in ['+', '-', '*', '/', '%']:
        a1 = stack.pop()
        a2 = stack.pop()
        if i == '+':
            stack.append(a2 + a1)
        elif i == '-':
            stack.append(a2 - a1)
        elif i == '*':
            stack.append(a2 * a1)
        elif i == '/':
            stack.append(a2 / a1)
        elif i == '%':
            stack.append(a2 % a1)
print(f"Result : {stack[-1]}")


# Infix to postfix
def infix_to_postfix(expression):
    precedence = {'+':1, '-':1, '*':2, '/':2, '%':2, '^':3}
    stack = []
    result = ""

    for char in expression:
        if char.isalnum():  # operand
            result += char
        elif char == '(':
            stack.append(char)
        elif char == ')':
            while stack and stack[-1] != '(':
                result += stack.pop()
            stack.pop()  # remove '('
        else:  # operator
            while stack and stack[-1] != '(' and precedence.get(char, 0) <= precedence.get(stack[-1], 0):
                result += stack.pop()
            stack.append(char)

    while stack:
        result += stack.pop()
    
    return result

# Test
expr = "A+(B*C-(D/E^F)*G)*H"
print("Postfix:", infix_to_postfix(expr))

'''
# First Greater Element

# Brute Force
lis=[4,2,6,10]
res=[-1]*len(lis)
for i in range(len(lis)):
    for j in range(i+1,len(lis)):
        if lis[i]<lis[j]:
            res[i]=lis[j]
            break
print(res)

# Stack
lis = [4, 2, 6, 10]
res = [-1] * len(lis)
stack = []
for i in range(len(lis) - 1, -1, -1):
    while stack and stack[-1] <= lis[i]:
        stack.pop()
    if stack:
        res[i] = stack[-1]
    stack.append(lis[i])

print(res)
