l=[4,6,4,8,9,2]

for i in range(0,len(l)):
    for j in range(i+1,len(l)):
        if l[i]>l[j]:
            temp=l[i]
            l[i]=l[j]
            l[j]=temp
print(l)

print("biggest: ",l[-1])
print("smallest:",l[0])
