# write a program to check given number by user is amstrong or not.
# (if yes return True, if number returns false.)


# def armstrongNum(num):

#     number = num
#     count = 0
#     while(number > 0):
#         count = count +1 
#         number = number // 10

#     sum = 0 
#     number = num
#     while(number > 0):
#         d = number % 10
#         sum = sum + d**count
#         number = number // 10

#     if(num == sum):
#         print(True)

#     else:
#         print(False)


# num = int(input('Enter number:'))

# armstrongNum(num)




def armstrongNum(num):

    number = num
    count = len(str(num))
    # while(number > 0):
    #     count = count +1 
    #     number = number // 10
    print(count)
    sum = 0 
    number = num
    while(number > 0):
        d = number % 10
        sum = sum + d**count
        number = number // 10

    if(num == sum):
        print(True)

    else:
        print(False)


num = int(input('Enter number:'))

armstrongNum(num)

