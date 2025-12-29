# example 1
def my_decorator(func):
    def wrapper():
        print("**************************")
        func()#hello()
        print("**************************")
        
    return wrapper

@my_decorator
def hello():
    print("Hello")

hello()

#example 2
def mydecorator(fun):
    print("**************")
    fun()
    print("**************")

@mydecorator
def hello():
    print("hello World")
