# find element in the list. 

li = [12, 25, 75, 47, 27, 35, 95]
n = int(input('Enter the number:'))

for i in li:
    if i == n:
        print(f'Awalable {i}.')
        break
else:
    print('Number is not awalabel...')
        