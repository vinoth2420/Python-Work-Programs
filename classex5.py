'''def AAA(a,*arg,**kwarg):
    print(a)
    print(arg)
    summ=0
    for i in arg:
        summ+=i
    print(f'total amount : {summ}')
    
    for key,value in kwarg.items():
        print(key,value)
       
            

AAA('customer',20,30,40,cof=20,tea=30,milk=40)
'''

n=50
for i in range(2,n//2+1):
    if n%i==0:
        print('not a prime number')
        break
    else:
        print('prime number')
        break
