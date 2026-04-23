a=[10,20,30,40,50]
k=0
su=0
b=[]
while(k<len(a)):
    for i in range(k+1,len(a)+1):
        for j in range(k,i):
            su=su+a[j]
            print(a[j],end=' ')
            b.append(su)
        print(f"--------{su}")
        su=0
        print()
    #print()
    k+=1
print(f"Maximum sum of elements in a list : {max(b)}")
