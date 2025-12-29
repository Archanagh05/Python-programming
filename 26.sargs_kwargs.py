def star_arguments(*args):
    temp = 0
    for i in args:
        temp += i 
    return temp

c=star_arguments(2,5,6,7)
print("sum :",c)


def karguments(**kwargs):
    for i,j in kwargs.items():
        print(i,":",j)

karguments(a=10,b=20,c=40)