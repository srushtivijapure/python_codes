# Define a dictionary
my_dict = {'a': 3, 'b': 1, 'c': 2}

# Sort the dictionary by value in ascending order
sorted_dict_asc = dict(sorted(my_dict.items(), key=lambda item: item[1]))

print("Dictionary sorted by value in ascending order:", sorted_dict_asc)

# Sort the dictionary by value in descending order
sorted_dict_desc = dict(sorted(my_dict.items(), key=lambda item: item[1], reverse=True))

print("Dictionary sorted by value in descending order:", sorted_dict_desc)
