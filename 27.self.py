# class student:
#     def __init__(self,name,age):
#       self.name = name
#       self.age = age 
#     def details(self):
#        return "name:"+self.name+"->"+"age:"+str(self.age)

# a = student("archana",25)

# print(a.details())


class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    
    def details(self):
        print("Name :"+self.name+ " " +"age :"+str(self.age))

a=student("Archana",25)
a.details()