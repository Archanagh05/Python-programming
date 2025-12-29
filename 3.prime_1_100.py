n=int(input("enter value:"))
if n==1:
    print("not prime")

for i in range(2,n+1):
    for j in range(2,i):
        if i%j==0:
            break
    else:
         print(i)

