def unpacking(x,y):
    c=x+y
    d=x-y
    return c,d

a1=10
a2=20
b1,b2=unpacking(a1,a2)

print("Sum is:{} \n sub is:{}".format(b1,b2))