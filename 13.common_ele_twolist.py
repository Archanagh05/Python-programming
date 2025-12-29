l1=[4,6,2,4,8]
l2=[6,3,4,9]

l3=[]

for i in l1:
    if i in l2:
        if i not in l3:
            l3.append(i)
print(l3)


# s=set(l1)
# s2=set(l2)
# r=s.intersection(s2)
# print(list(r))
