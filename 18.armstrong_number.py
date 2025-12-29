# An Armstrong number (also called a Narcissistic number) is a number that is equal to the sum of its own digits
# raised to the power of the number of digits.

n=153
c=str(n)
le=len(c)
print(c)
sum=0
for i in c:
    sum=sum+int(i)**le
print(sum)
if sum==n:
    print("armstrong")
else:
     print(" not armstrong")


# lst=n%10
# c=n//10
# m=c%10
# f=n//100

# sum=f**3+m**3+lst**3
# print(sum)