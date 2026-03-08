'''def singleList(l):
    if not l:
        return []
    
    if type(l[0]) == list:
        return singleList(l[0]) + singleList(l[1:])
    else:
        return [l[0]] + singleList(l[1:])

l = eval(input())
print(singleList(l))


def patten(n):
    for row in range(1,n+1):
        for col in range(1,row+1):
            print('*',end=' ')
        print()

patten(5)

def patten(n):
    spaces=n//2
    stars=1
    for row in range(1,n+1):
        for sp in range(1,spaces+1):
            print(' ',end=' ')
        for st in range(1,stars+1):
            print('*',end=' ')
        print()
        if row<=n//2:
            spaces-=1
            stars+=2
        else:
            spaces+=1
            stars-=2

patten(5)
'''

text = input("Enter a string: ")
vowels = "aeiouAEIOU"
vowel_count = {}
total_vowels = 0

for char in text:
    if char in vowels:
        total_vowels += 1
        vowel_count[char] = vowel_count.get(char, 0) + 1

print("Total number of vowels:", total_vowels)

for vowel, count in vowel_count.items():
    print(vowel, ":", count)




































