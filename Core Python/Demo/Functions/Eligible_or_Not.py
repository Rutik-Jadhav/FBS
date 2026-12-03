# WAP program to check that the boy or girl is eligible for marry or not(for boy age>21 and for girls age>18).

# with parameter without return type 

def Marry(gender, age):
    if(gender == 'M'):
        if(age>21):
            print('Boy eligible for marry.')

        else:
            print('Boy is not eligible for marry.')

    else:
        if(age>18):
            print('Girl eligible.')
        else:
            print('Girl is not eligible.')

gender = input('Enter the gender(M/F):')
age = int(input('Enter the age:'))

Marry(gender,age)

# with parameter with return type

def Marry(gender, age):
    if(gender == 'M'):
        if(age>21):
            return "Eligible boy"

        else:
            return "Not eligible boy"

    else:
        if(age>18):
            return "Eligible girl"
        else:
            return "Not eligible girl"

gender = input('Enter the gender(M/F):')
age = int(input('Enter the age:'))

result=Marry(gender,age)
print(result)

# without parameter with return type

def Marry():
    gender = input('Enter the gender(M/F):')
    age = int(input('Enter the age:'))
    if(gender == 'M'):
        if(age>21):
            return "Eligible boy"

        else:
            return "Not eligible boy"

    else:
        if(age>18):
            return "Eligible girl"
        else:
            return "Not eligible girl"

result=Marry()
print(result)

# without parameter without return type 

def Marry():
    gender = input('Enter the gender(M/F):')
    age = int(input('Enter the age:'))
    if(gender == 'M'):
        if(age>21):
            print('Boy eligible for marry.')

        else:
            print('Boy is not eligible for marry.')

    else:
        if(age>18):
            print('Girl eligible.')
        else:
            print('Girl is not eligible.')

Marry()