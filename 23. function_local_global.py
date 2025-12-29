# local() and global() variabels
g=10

def fun1():
    # checking scope of variable
    g= 8.3
    print(locals())
    print(globals())
    print("local:",g)

fun1()
print("global:",g)

print(g)
def fun2 ():
    global g
    g=20

fun2()
print(g)



