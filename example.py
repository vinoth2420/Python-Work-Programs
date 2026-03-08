'''n=int(input())
for i in range(2,n//2+1):
    if n%i==0:
        print(' n is not prime',n)
    else:
        print('n is prime',n)
        


n=int(input())
for i in range(1,n+1):
    if i%2==0:
        print('n is even',i)
    else:
        print('n is odd',i)
'''

n=int(input())
dummy=n
summ=0
l=len(str(n))
while dummy>0:
    rem=dummy%10
    dummy//=10
    summ+=rem**l
if n==summ:
    print(n)
else:
    print('n is not')
    
