# Armstrong numbers in a given range using nested loops

# Input range
ll = int(input())
ul = int(input())

# Outer loop → iterate through numbers in range
for n in range(ll,ul+1):
    dummy=n
    summ=0
    l=len(str(n))
    while dummy>0:
        rem=dummy%10
        summ+=rem**l
        dummy//=10
    if summ==n:
        print(n)
    
    
# Armstrong numbers in a given range first nth numbers using nested loops

t=int(input())
c=0
n=1
while c<t:
    dummy=n
    summ=0
    l=len(str(n))
    while dummy>0:
        rem=dummy%10
        summ+=rem**l
        dummy//=10
    if summ==n:
        print(n)
        c+=1
    n+=1

# Armstrong numbers in a given range  the ( 6 to 10 position of numbers )using nested loops

t=int(input())
c=0
n=1
while c<t:
    dummy=n
    summ=0
    l=len(str(n))
    while dummy>0:
        rem=dummy%10
        summ+=rem**l
        dummy//=10
    if summ==n:
        c+=1
        if c>5 and c<11:
            print(n)
    n+=1
