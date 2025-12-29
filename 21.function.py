# def add(x,y):
#     res=x+y
#     return res

# a=add(12,23)
# print(a)


# def mul(x,y):
#     c=x*y
#     return c
# a=mul(3,7)
# print(a)

# def two_operation(x,y):
#     total=x+y
#     avg=total/2
#     return total,avg

# a,b=two_operation(5,70)
# print('total:',a,'\navg :',b)

# function variable key words args

def add(**kwargs):
    s=0
    print(kwargs)
    print(type(kwargs))
    lt=kwargs.items()
   
    for i,x in lt:
        s=s+x
        print(i,x)
    print('sum: ',s)
add(a=10,b=20,c=30)