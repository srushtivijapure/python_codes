# Define two example sets
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

# Intersection of sets
intersection = set1.intersection(set2)
print("Intersection:", intersection)

# Union of sets
union = set1.union(set2)
print("Union:", union)

# Set difference
difference = set1.difference(set2)
print("Set difference (set1 - set2):", difference)

# Symmetric difference
symmetric_difference = set1.symmetric_difference(set2)
print("Symmetric difference:", symmetric_difference)

# Clearing a set
set1.clear()
print("Set 1 after clearing:", set1)
