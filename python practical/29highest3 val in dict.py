# Sample dictionary
my_dict = {'a': 100, 'b': 200, 'c': 300, 'd': 400, 'e': 500}

# Sort the dictionary by values in descending order and get the top three values
highest_values = sorted(my_dict.values(), reverse=True)[:3]

print("The highest 3 values in the dictionary:", highest_values)
