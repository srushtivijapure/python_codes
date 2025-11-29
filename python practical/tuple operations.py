
def max_min_tuple(tup):
    return max(tup), min(tup)

# Function to find repeated items from a tuple
def find_repeated_items(tup):
    repeated_items = []
    for item in tup:
        if tup.count(item) > 1 and item not in repeated_items:
            repeated_items.append(item)
    return repeated_items

def number_to_words(number):
    num_to_word = {
        '0': 'Zero', '1': 'One', '2': 'Two', '3': 'Three', '4': 'Four',
        '5': 'Five', '6': 'Six', '7': 'Seven', '8': 'Eight', '9': 'Nine'
    }
    return ' '.join(num_to_word[digit] for digit in str(number))

# Example tuple
my_tuple = (1, 3, 5, 7, 9, 3, 2, 4, 6, 8, 2, 1)

# Test the functions
print("Maximum and minimum:", max_min_tuple(my_tuple))
print("Repeated items:", find_repeated_items(my_tuple))
print("Numbers in words:", [number_to_words(num) for num in my_tuple])
