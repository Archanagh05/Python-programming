class parent():
    def details(self):
        print("this is parent class")

class child(parent):
    def info(self):
        print("this is child class")

s=child()
s.details()
s.info()


# The Child class inherits properties and methods from the Parent class.

# So the child can use both its own methods and the parent’s methods.