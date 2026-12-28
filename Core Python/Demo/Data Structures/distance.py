path=input('Enter the path:')

path = path.upper()
x=0
y=0
for step in path:
    if(step=='N'):
        y+=1
    elif(step=='S'):
        y-=1
    elif(step=='E'):
        x+=1
    elif(step=='W'):
        x-=1
    else:
        print('Invalid path')
        break
else:
    dis=((x**2)+(y**2))**0.5
    print(f'shortest distanse of your path is {dis} unit.')