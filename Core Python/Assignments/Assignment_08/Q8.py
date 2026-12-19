# Q8. Write a program to check if entered number is a palindrome or not.


def palindrome(n):

    temp = n
    rev = 0
    while(temp>0):
        digit = temp % 10
        rev = rev * 10 + digit
        temp = temp // 10

    if(rev == n):
        print(f'The {n} is Palindrome Number.')

    else:
        print(f'The {n} is Not a Palindrome Number.')

n = int(input('Enter the number:'))
palindrome(n)