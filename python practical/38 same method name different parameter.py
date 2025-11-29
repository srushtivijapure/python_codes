class PrintIntegerAndChar:
    def print_sequence(self, n, c):
        print("Integer:", n)
        print("Character:", c)
    
    def print_sequence(self, c, n):
        print("Character:", c)
        print("Integer:", n)

# Test the class methods
obj = PrintIntegerAndChar()
obj.print_sequence(5, 'A')  # Calls the second method
obj.print_sequence('B', 10)  # Calls the first method
