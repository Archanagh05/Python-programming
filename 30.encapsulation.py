class student :
    def __init__(self,name):
        # privete fields/ variable
        self.__name=name  
    
    # public method
    def showName(self):
        print("Name :"+self.__name)

s=student("Archana")
s.showName()


# __name is private, so it’s hidden from outside the class.

# We can’t access it directly like s.__name.

# We use the method show_name() to access it safely. this is Encapsulation