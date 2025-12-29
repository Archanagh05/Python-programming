# Counting occurrence (frequency) of characters in a string means finding how many times each character appears in the given string.

# simplest way
st="archanaghongte"
d2={}
for i in st:
    if i not in d2:
        d2[i]=1
    else:
        d2[i]+=1
print(d2)


# anathor way 
st="archanaghongte"
nl=[]
for i in st:
    count=0
    for j in range(0,len(st)):
            if st[j]==i:
                count=count+1
    ns=i+' '+str(count)
    
    nl.append(ns)
# print(nl)

op=[]   
for i in nl:
    if i not in op:
         op.append(i)
print(op)


#find occurance of single character
# st="archanaghongte"
# count=0
# for i in range(0,len(st)):
#      if st[i]=="e":
#           count=count+1
# print("e",count)