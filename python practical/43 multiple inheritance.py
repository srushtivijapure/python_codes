class ClassA:
    def method_a(self):
        print("Method A from Class A")


class ClassB:
    def method_b(self):
        print("Method B from Class B")


class ClassC(ClassA, ClassB):
    def method_c(self):
        print("Method C from Class C")


# Test the classes
obj_c = ClassC()
obj_c.method_a()  # Accessing method from ClassA
obj_c.method_b()  # Accessing method from ClassB
obj_c.method_c()  # Accessing method from ClassC
