# Define the dictionaries
d1 = {'a': 100, 'b': 200, 'c': 300}
d2 = {'a': 300, 'b': 200, 'd': 400}

# Combine the dictionaries adding values for common keys
combined_dict = {}

# Iterate through keys of both dictionaries
for key in d1.keys() | d2.keys():
    combined_dict[key] = d1.get(key, 0) + d2.get(key, 0)

print("Combined dictionary:", combined_dict)
