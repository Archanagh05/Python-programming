a="aaruaa"
# rv=''
# for i in range(len(a)-1,-1,-1):
#     rv=rv+a[i]


# if a==rv:
#     print("its palindrome")
# else:
#     print("not palindrome")


print('a is palindrome') if a[::-1]==a[::] else  print('a is not palindrome')