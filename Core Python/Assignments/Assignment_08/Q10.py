# Q10. WAP to check if a given number is Armstrong number or not. For each task create separate functions.



def count_digits(num):
    count = 0
    while num > 0:
        count += 1
        num //= 10
    return count


def check_armstrong(num):
    temp = num
    power = count_digits(num)
    total = 0

    while num > 0:
        rem = num % 10
        total = total + rem ** power
        num = num // 10

    if temp == total:
        return True
    else:
        return False


n = int(input("Enter a number: "))

if check_armstrong(n):
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")
