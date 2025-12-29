l=[8,9,5,7,5,3,2,7,8]
nl=[]

for i in l:
    if i not in nl:
        nl.append(i)
print(nl)

# c=set(l)
# print(list(c))