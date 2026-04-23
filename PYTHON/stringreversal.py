from collections import Counter
word = input()
c = Counter(word)
for val,k in c.most_common():
    print(val+str(k),end= '')
