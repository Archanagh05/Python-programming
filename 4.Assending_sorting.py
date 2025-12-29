l=[5,8,5,3,7,2]

for i in range(0,len(l)):
    for j in range(i+1,len(l)):
        if l[i]>l[j]:
            l[i],l[j]=l[j],l[i]
            # temp=l[i]
            # l[i]=l[j]
            # l[j]=temp
print(l)




