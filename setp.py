#write a program to print how many vowels are present in given string?
#step1 - takeing input from the user as 'hai'
#step2 - taking c value as 0 , consider there is volwels are not present in the string.
#step3 - create a variable v='aeiouAEIOU' , the v varibale contain the vowels characters.
#step4 - creating a for loop with range and collection data type.

#iteration 1 - getting a ele from the loop
#getting the ele form the loop, check the if condition
#ele in v ('h' in 'aeiouAEIOU')
#if the element is not present in the vowels the c value is not change
#the c value is 0

#iteration 2 - getting a ele from the loop
#getting the ele form the loop, check the if condition
#ele in v ('a' in 'aeiouAEIOU')
#if the element is  present in the vowels the c value is change
#the c value is 1

#iteration 3 - getting a ele from the loop
#getting the ele form the loop, check the if condition
#ele in v ('i' in 'aeiouAEIOU')
#if the element is  present in the vowels the c value is change
#the c value is 2

#step4 - end the for loop
#step5 - print the how many vowels are present in the string c value is 1.

s=input()
c=0
v='aeiouAEIOU'
for ele in s:
    if ele in v:
        c+=1
print(c)

