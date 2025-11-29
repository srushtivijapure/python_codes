# Sample Data
data = [
    {"V": "S001"}, {"V": "S002"}, {"VI": "S001"}, {"VI": "S005"},
    {"VII": "S005"}, {"V": "S009"}, {"VIII": "S007"}
]

# Collect unique values in a set
unique_values = set()

# Iterate through the list of dictionaries
for d in data:
    # Extract values from each dictionary and add them to the set
    for value in d.values():
        unique_values.add(value)

# Print the unique values
print("Unique values in the dictionary:", unique_values)
