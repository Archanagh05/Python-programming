class parent():
    def show(self):
        print("this is parent")

class child (parent):
    def details(self):
        super().show()
        print("this is child")

c=child()
c.details()