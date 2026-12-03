def emp(**data):
    for key , val in data.items():
        print(key, ':', val)

emp(id=101, name='Hrutik', sal= 35000, dept='IT')