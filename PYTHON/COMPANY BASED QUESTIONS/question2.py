# Method - 1
'''n = int(input())
if(0<n<2001):
    print("Estimated Time : 25 minutes")
elif(2001<n<4001):
    print("Estimated Time : 35 minutes")
elif(4000<n<7001):
    print("Estimated Time : 45 minutes")
elif(n<0):
    print("Estimated Time : 0 minutes")
else:
    print("OVERLOADED")'''

# Method - 2
items = [
    (0,0,"es_time : 0 minutes"),
    (1,2001,"Estimated Time : 25 minutes"),
    (2001,4001,"Estimated Time : 35 minutes"),
    (4001,7001,"Estimated Time : 45 minutes"),
    (7001,10000,"OVERLOADED")
]