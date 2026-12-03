# Default parameter
# def greet(name,msg="hi"):
#     print(f"{msg} {name}")
# greet("Rutik","WellCome ")
# greet("Abhioshek")

# 2. variable-length argument
# def add(a,b):
#     print(a+b)

# add(12,3.5)

# def add(*a):
#     sum=0
#     for i in a:
#         sum+=i
#     print(sum)

# add(12,1,4,5,6,7)


# 3. keyword Argument
# def greet(name,msg):
#     print(f"{msg} {name}")

# greet("Mihir", msg="WellCome")
# greet('wel', name='mihir')


# Keyword variable length
# argument
def students(**a):
    print(a)

students(name="Suraj", rollno=12, FrName="Rajesh", Marks=63)