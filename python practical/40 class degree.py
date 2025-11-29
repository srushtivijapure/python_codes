class Degree:
    def get_degree(self):
        print("I got a degree")

class Undergraduate(Degree):
    def get_degree(self):
        print("I am an Undergraduate")

class Postgraduate(Degree):
    def get_degree(self):
        print("I am a Postgraduate")

# Test the classes
degree_obj = Degree()
degree_obj.get_degree()

undergraduate_obj = Undergraduate()
undergraduate_obj.get_degree()

postgraduate_obj = Postgraduate()
postgraduate_obj.get_degree()
