# *
# **
# ***
# ****

for i in range(0,4):
    for j in range(0,i+1):
        print("*",end="")
    print()

# a 
# b c 
# d e f 
# g h i j 

ch = ord('A')

for i in range(1, 6):
    for j in range(1,i+1):
        print(chr(ch),"",end="")
        ch += 1
    print()


# A 
# B B 
# C C C 
# D D D D

ch=ord("A")
for i in range(1,5):
    for j in range(1,i+1):
        print(chr(ch),"",end="")
    ch=ch+1
    print()



# *****
# ****
# ***
# **
# *

for i in range(4,-1,-1):
    for i in range(0,i+1):
        print("*","",end="")
    print()



# A A A A A A 
# B B B B B 
# C C C C 
# D D D 
# E E 
# F 

ch=ord("A")
for i in range(6,-1,-1):
    for j in range(1,i+1):
        print(chr(ch),"",end='')
    ch=ch+1
    print()

#      *
#     * *
#   * * * *
#  * * * * *

for i in range(1,6):
    for j in range(6,i,-1):
        print(' ',end="")
    for k in range(1,i):
        print('*','',end="")
    print()


#     A 
#    B C 
#   D E F 
#  G H I J 

ch=ord("A")
for i in range(1,6):
    for j in range(6,i,-1):
        print(" ", end="")
    for k in range(1,i):
        print(chr(ch),"" ,end="")
        ch=ch+1
    print()

