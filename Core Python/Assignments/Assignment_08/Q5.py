# Q5. Sum of all prime numbers between 1 to n


def primeNumber(n):

    sum = 0
    for var in range(1, n+1):
        
        for i in range(2, var):
            if(var % i == 0):
                break

        else:
            sum += var
    return sum 

n = int(input('Enter the number:'))
result = primeNumber(n)
print(result)



