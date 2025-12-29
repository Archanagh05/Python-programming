from abc import ABC, abstractmethod

class vehical(ABC):
    @abstractmethod
    def start(self):
        pass

class bike(vehical):
    def start(self):
        print("this is car")

b=bike()
b.start()