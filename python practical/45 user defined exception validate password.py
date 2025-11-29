class PasswordError(Exception):
    pass


def validate_password(password):
    correct_password = "password123"
    if password != correct_password:
        raise PasswordError("Incorrect password. Please try again.")
    else:
        print("Password is correct. Access granted.")


# Test the function
try:
    password = input("Enter the password: ")
    validate_password(password)
except PasswordError as e:
    print("Error:", e)
