class Area:
    def print_area(self, length, breadth=None):
        if breadth is None:
            print("Area of square:", length ** 2)
        else:
            print("Area of rectangle:", length * breadth)

# Test the class methods
obj = Area()
obj.print_area(5)  # Calls the first method for square
obj.print_area(4, 6)  # Calls the second method for rectangle
