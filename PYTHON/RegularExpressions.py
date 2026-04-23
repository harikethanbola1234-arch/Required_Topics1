import re

text="My name is Hari Kethan 4235 and he is the most 35 beautiful guy Hari in this generation"

# It is used to search one word in a text and return INDEX
print(re.search("Hari",text))

# It is used to find all words that placed in a text and it returns like a LIST
print(re.findall("Hari",text))

# It is for replacing the word from a text and print entire text
print(re.sub("Kethan","Bola",text))

# It is for replacing the word from a text and print entire text and also returns how many times we replaced
print(re.subn("Kethan","Bola",text))
'''''''''''''''''''''''''''''''''META CHARACTERS'''''''''''''''''''''''''''''''''
# It return the 1st occured digit
match=re.search(r"\d",text)
if match:
    print(match.group())
else:
    print("NO DIGIT")

# It returns the entire digits from a text in LIST

match=re.findall(r"\d+",text)
if match:
    print(match)
else:
    print("NO DIGIT")


if re.match("My",text):
    print("Yes")
else:
    print("NO")

for i in re.finditer("Hari",text):
    print(i.group(),i.start(),i.end(),i.span())


print(re.search(r"\d",text))

print(re.findall(r"[A-Z]\w*",text))

print(re.sub(r"\d",'#',text))

pattern=r"\s+"
print(re.split(pattern,text))

word="HelloWorld"
pattern = r'^Hello+World$'
print(re.search(pattern,word))

word="123 Hari 456"
pattern=r'\d{3}'
print(re.findall(pattern,word))

word="Hari Kethan Bola"
pattern = r'^Hari Kethan+\s+Bola$'
for i in re.finditer(pattern,word):
    print(i.group())

word = "cat and dog are best friends these two cats and dogs are very friendly together"
pattern=r'cat|dog'
print(re.findall(pattern,word))

word="I Love PYTHON Programming"
print(re.search("python",word,re.I).group())

word="My mailid is harikethanbola1234@gmail.com and my friend is charanmancha@gmail.com"
pattern = r'\b[\w._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b'
print(re.findall(pattern,word,re.I))
