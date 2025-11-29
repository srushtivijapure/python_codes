class Circle:
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        area=3.14*(self.radius**2)
        print("area for circle with given radius is",area)
    def perimeter(self):
        perimeter=2*3.14*self.radius
        print("perimeter for circle with given radius is",perimeter)
obj=Circle(22)
obj.area()
obj.perimeter()

        
        
