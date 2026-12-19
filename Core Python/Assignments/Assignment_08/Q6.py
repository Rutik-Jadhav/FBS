# Q6. Write a program to find print the following Fibonacci series using functions: 1 1 2 3 5 8 n terms


def fibo(n):
  a = 1
  b = 1
  x = 1
  while(x<=n):
    c = a + b
    print(a, end= ' ')
    a = b
    b = c
    x+=1
    
n = int(input('Enter the number:'))
fibo(n)