l=[]
n=int(input("enter the length of list :"))
for i in range(n):
    num=int(input("enter no for list :"))
    l.append(num)

print(l)

for i in range(0,len(l)):
    for j in range(i+1,len(l)):
        if l[i]<l[j]:
            temp=l[i]
            l[i]=l[j]
            l[j]=temp
        
print(l)