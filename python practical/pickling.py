import pickle
class Student:
    def __init__(self,name):
        self.name=name
obj=Student("srush")
with open("f1.txt","wb")as w:
    pickle.dump(obj,w)
with open("f1.txt","rb")as f:
    loaded_name=pickle.load(f)
print(loaded_name)

    
