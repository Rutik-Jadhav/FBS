# Q9. Write a program to check if entered year is a leap year or not.


def leapYear(n):

    if(n % 4 == 0):
        print(f'{n} i sa leap year.')

    else:
        print(f'{n} is not a leap year.')

n = int(input('Enter the year:'))
leapYear(n)

