# Create a dictionary
my_dict = {'name': 'John', 'age': 30, 'city': 'New York'}

# Access elements
print("Accessing elements:")
print("Name:", my_dict['name'])
print("Age:", my_dict['age'])
print("City:", my_dict['city'])

# Update elements
my_dict['age'] = 35
print("\nAfter updating age:", my_dict)

# Delete an element
del my_dict['city']
print("\nAfter deleting city:", my_dict)

# Display the dictionary
print("\nDisplaying dictionary:")
for key, value in my_dict.items():
    print(key, ":", value)
