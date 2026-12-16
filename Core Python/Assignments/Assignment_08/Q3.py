# Q3. Write a program to find sum of following series using functions :
# a. 1+ 2 + 3 + 4+..... + n
# b. 1!+ 2! + 3! + 4!+..... + n!
# c. 1^1 + 2^2 + 3^3+ ...... n^n


def additionSeries(n):

    x = 0
    sum = 0
    while(x <= n):
        sum = sum + x
        x+=1

    print(sum)
n = int(input('Enter the number:'))

def fact(n):
    fact = 1
    for i in range(1, n+1):
        fact*=i
    return fact
result = fact(n)


def powerSum(n):
    # x = 1
    sum = 0 
    for i in range(1,n+1):
        sum = sum + (i**i)
        # x+=1
    return sum
res = powerSum(n)



    
additionSeries(n)
print(result)
print(res)