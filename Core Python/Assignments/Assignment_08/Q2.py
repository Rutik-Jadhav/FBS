# Q2. Write a program to calculate area of circle


def circleArea(r):
    area = 3.14*r**2
    print(f'The area of the circle is {area}.')
    
r = float(input('Enter the Radious of the circle:'))
circleArea(r)