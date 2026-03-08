'''#case 1
n=int(input())
prime=True
for i in range(2,n):
    if n%i==0:
        prime=False
        break

rev=int(str(n)[::-1])
rev_prime=True
for i in range(2,rev):
    if rev%i==0:
        rev_prime=False
        break

if prime and rev_prime and n!=rev:
    print('emirp number')
else:
    print('not a emirp number')
'''

#case 2
ll=int(input())
ul=int(input())
prime=True
for i in range(ll,ul):
    for j in range(2,i):
        if i%j==0:
            prime=False
            break
        
    rev=int(str(i)[::-1])
    rev_prime=True
    for i in range(2,rev):
        if rev%i==0:
            rev_prime=False
            break

    if prime and rev_prime and i!=rev:
        print('emirp number')
    else:
        print('not a emirp number')
