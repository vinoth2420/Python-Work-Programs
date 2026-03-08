s=input()
ac=0
dc=0
sc=0
for ele in s:
    if ele.isalpha():
        ac+=1
    elif ele.isdigit():
        dc+=1
    else:
        sc+=1
print(ac)
print(dc)
print(sc)

