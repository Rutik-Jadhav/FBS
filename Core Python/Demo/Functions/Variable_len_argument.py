# for loop is used to iterate the values from iterables.
# 



def add(*data):
    sum = 0
    for val in (data):
        sum= sum+val

    print(sum)

add(10,20,30,40)