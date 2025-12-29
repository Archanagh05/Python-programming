n=int(input("enter value: "))


if n==0:
    print("not prime")
else: 
    for i in range(2,n):
        if n%i==0:
            print(" not prime")
            break
    else:
        print(" prime")


# n=int(input("enter the number:"))

# flag=True

# if n==0:
#     print("not prime")

# for i in range (2,n):
#     if n%i==0:
#         flag=False

# if flag==True:
#     print("prime")
# else:
#     print("not prime")
        
