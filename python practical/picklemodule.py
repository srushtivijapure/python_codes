import pickle
class std:
    def __init__(self,na,ro,gen):
        self.name=na
        self.roll=ro
        self.gen=gen
    def display(self):
        print("Name:",self.name)
        print("rollno:",self.roll)
        print("Gendor:",self.gen)
f=open("file1.txt","wb")
s=std("srushti",74,"female")
pickle.dump(s,f)
print("Reading")
f.close()
f1=open("file1.txt","rb")
obj=pickle.load(f1)
print("info")
obj.display()
f1.close()
