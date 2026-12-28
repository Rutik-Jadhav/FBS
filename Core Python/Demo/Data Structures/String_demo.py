a = 'I am Hrutik.'


# By using traversing.
ch = input('Enter the character:')
for i in a:
    if(i == ch):
        print('Found')
        break

else:
    print('Not Found....')


# Withount traversing.

if ch in a:
    print('Found')

else:
    print('Not found....')