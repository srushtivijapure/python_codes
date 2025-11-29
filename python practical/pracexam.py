class Degree:
    def getDegree(self):
        print("I got a Degree")
class Undergraduate(Degree):
    def getDegree(self):
         print("I am an Undergraduate")
class Postgraduate(Degree):
    def getDegree(self):
        print("I am a Postgraduate")

o1=Degree()
o1.getDegree()

o2=Undergraduate()
o2.getDegree()

o3=Postgraduate()
o3.getDegree()




        
    
    
