
sample_string = "Hello, World!"

# Capitalize the first letter of the string
capitalized_string = sample_string.capitalize()
print("Capitalized:", capitalized_string)

# Count the occurrences of a specific character which is "l"
char_count = sample_string.count('l')
print("Count of 'l':", char_count)

# Check if the string ends with a certain suffix
ends_with_world = sample_string.endswith('World!')
print("Ends with 'World!':", ends_with_world)

# Replace a substring with another substring
replaced_string = sample_string.replace('Hello', 'Hi')
print("Replaced:", replaced_string)

# Split the string into a list based on a delimiter
split_string = sample_string.split(',')
print("Split:", split_string)

#isupper,islower actually it returns true or false 
if (sample_string.isupper):
    print("true")
elif (sample_string.islower):
    print("is lower")
else:
    print("ok")

#find,index-searches the string for specified value and returns the position where it was found
f=sample_string.find("e")
print(f)
i=sample_string.find("W")
print(i)

#isspace-returns true if all characters in string are whitespace
print("are whitespace",sample_string.isspace())

#isnumeric-returns true if all characters in string are numeric
print("are numeric",sample_string.isnumeric())

#isspace-returns true if all characters in string are digits
print("are digits",sample_string.isdigit())

#isspace-returns true if all characters in string are alphabet
print("are alphabet",sample_string.isalpha())

#isspace-returns true if all characters in string are alphanumeric
print("are alphanumeric",sample_string.isalnum())

# Convert the string to lowercase
lowercase_string = sample_string.lower()
print("Lowercase:", lowercase_string)

#rfind,rindex-searches the string for specified value and returns the last position where it was found
print("r_find d",sample_string.rfind("d"))
print("i_find d",sample_string.rfind("H"))

"""# Convert the string to uppercase
uppercase_string = sample_string.upper()
print("Uppercase:", uppercase_string)

# Check if the string starts with a certain prefix
starts_with_hello = sample_string.startswith('Hello')
print("Starts with 'Hello':", starts_with_hello)

# Join a list of strings into a single string with a delimiter
joined_string = '-'.join(split_string)
print("Joined:", joined_string)"""

#wap that accepts a string and calculate the number of upper case letters and lower case letters
def count_upper_lower(string):
    upper_count=0
    lower_count=0

    for char in string:
        if char.isupper():
            upper_count+=1
        elif char.islower():
            lower_count+=1
    return upper_count,lower_count
string ="How Are You"
upper,lower=count_upper_lower(string)
print("number of upper cases",upper)
print("number of lower cases",lower)


























