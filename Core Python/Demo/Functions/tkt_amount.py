def tktAmount(age, tktamt):
    if(age<=12):
        disc = 30
    elif(age>=59):
        disc = 50
    else:
        disc = 0
    amount = tktamt - disc*tktamt/100
    return amount


num = int(input('how much perspns:'))
tktamt = int(input('Enter the tkt amount:'))
Total = 0

for i in range(1, num+1):
    age = int(input('Enter the age:'))
    Total += tktAmount(age,tktamt)
print(Total)