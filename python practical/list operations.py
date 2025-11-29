numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def sum_of_list(lst):
    return sum(lst)


def product_of_list(lst):
    result = 1
    for item in lst:
        result *= item
    return result

def largest_number(lst):
    return max(lst)

def smallest_number(lst):
    return min(lst)

def reverse_list(lst):
    return lst[::-1]

def common_items(lst1, lst2):
    return list(set(lst1) & set(lst2))

def even_items(lst):
    return [item for item in lst if item % 2 == 0]

print("Sum of list:", sum_of_list(numbers))
print("Product of list:", product_of_list(numbers))
print("Largest number:", largest_number(numbers))
print("Smallest number:", smallest_number(numbers))
print("Reversed list:", reverse_list(numbers))
print("Common items from two lists:", common_items(numbers, [2, 4, 6, 8, 10]))
print("Even items from the list:", even_items(numbers))
