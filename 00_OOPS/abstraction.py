from abc import ABC , abstractmethod

# for area and volume 
class Shape:
    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def volume(self):
        pass

class rectangle(Shape):
    def __init__(self, length:int, breath:int):
        self.length=length
        self.breath=breath
    def area(self):
        print(self.length*self.breath)
        
    def volume(self):
        print(self.length*self.breath)

r1=rectangle(2,3)
r1.area()
