# Q7. Write a program find reverse of a number


def reverse(n):
    
    while(n>0):
        d = n % 10 
        print(d, end='')
        n = n // 10

n = int(input('Enter the number:'))
reverse(n)