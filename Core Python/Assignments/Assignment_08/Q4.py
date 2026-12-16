# # Q4. Sum of all odd numbers between 1 to n


def oddNumber(n):
    sum = 0
    for i in range(1, n+1):
        if(i % 2 != 0):
            sum = sum + i

        else:
            continue

    return sum
n = int(input('Enter the number:'))
result = oddNumber(n)
print(result)




