dict = {1:'Virat',2:'Rohit',3:'bhai'}

# for i in dict.values():
#     print(i)
print(dict)
list=["Vishal","Rutik","Tushar"]
count=0
for i in dict.keys():
    dict[i]=list[count]
    count+=1
print(dict)
