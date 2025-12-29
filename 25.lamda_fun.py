a=lambda x:x**2 
print(a(8))

l=[1,2,3,4]
c=list(map(lambda x:x**2 ,l))
print(c)

d=list(filter(lambda x:x%2==0 ,l))
print(d)

f=list(sorted(l,key=lambda x:x,reverse=True))
print(f)