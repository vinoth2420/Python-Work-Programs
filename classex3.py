'''#case 1
s=input('enter a string:')
word=s.split()
repeated_word=max(word, key=word.count)
print('most repeated word:',repeated_word)
 

#case 2
s=input('enter a string:')
char = max (s, key=s.count)
print('most repeated character:',char)

#case 3
s=input('enter a string:')
word=s.split()
longest=max(word, key=len)
print('lengthiest word:',longest)




print('tomato and chilli')
print('fresh')
sv=sellingveg
sh=sellingveg
print(sellingveg)
print(sv)
print(sh)
sellingveg()
sv()
sh()

'''









def isPrime(n):
    if n>1:
        
        for i in range(2,n//2+1):
            if n%i==0:
                return False
        else:
            return True
    else:
        return False

def primeNumber(ll,ul):
    for n in range(ll,ul+1):
        if isPrime(n):
            print(n)
primeNumber(1,50)

















































