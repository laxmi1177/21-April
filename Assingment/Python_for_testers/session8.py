
# task 1: Write a Python function is_valid_email(email) that checks if a given string is a valid email address using string methods (like find, count, startswith, endswith) and returns True or False.<br><br><em><strong>Hint:</strong> Check for exactly one '@', at least one '.', and that '@' is not at the start or end.</em>
print("--------------------------------------------------------------------")

def is_valid_email(email):
    # Check for exactly one '@'
    if email.count('@') != 1:
        return False

    # Find position of '@'
    at_position = email.find('@')

    # '@' should not be at the start or end
    if at_position == 0 or at_position == len(email) - 1:
        return False

    # Check for at least one '.' after '@'
    dot_position = email.find('.', at_position)

    if dot_position == -1:
        return False

    # '.' should not be immediately after '@'
    if dot_position == at_position + 1:
        return False

    # Email should not end with '.'
    if email.endswith('.'):
        return False

    return True

# Test examples
print(is_valid_email("student@gmail.com"))
print(is_valid_email("student@gmail"))
print(is_valid_email("@gmail.com"))
print(is_valid_email("student@gmail.com.test"))

# task 2: Create a function validate_username(username) that returns True only if the username is at least 6 characters, contains only letters and numbers, and does not start with a digit.
print("--------------------------------------------------------------------")
def validate_username(username):
    # Check minimum length
    if len(username) < 6:
        return False

    # Check that username contains only letters and numbers
    if not username.isalnum():
        return False

    # Check that username does not start with a digit
    if username[0].isdigit():
        return False

    return True

# Test examples
print(validate_username("Priya123"))
print(validate_username("Priya1"))
print(validate_username("123Priya"))
print(validate_username("Priya@123"))


# task 3: Build a password strength checker function check_password_strength(password) that returns 'Weak', 'Medium', or 'Strong' based on these rules: Weak if less than 6 characters, Medium if at least 6 and contains letters and numbers, Strong if it also contains at least one special character (!@#$%^&*).
print("--------------------------------------------------------------------")
# Weak → fewer than 6 characters
# Medium → at least 6 characters and contains letters + numbers
# Strong → Medium conditions + at least one special character
def check_password_strength(password):
    # Weak if password has fewer than 6 characters
    if len(password) < 6:
        return "Weak"

    has_letter = False
    has_number = False
    special_characters = "!@#$%^&*"
    has_special = False

    # Check each character
    for char in password:
        if char.isalpha():
            has_letter = True
        elif char.isdigit():
            has_number = True
        elif char in special_characters:
            has_special = True

    # Strong password
    if has_letter and has_number and has_special:
        return "Strong"

    # Medium password
    elif has_letter and has_number:
        return "Medium"

    # Otherwise Weak
    else:
        return "Weak"

# Test examples
print(check_password_strength("abc"))
print(check_password_strength("Priya123"))
print(check_password_strength("Priya@123"))
print(check_password_strength("abcdef"))

# task 4: Given a list of strings representing Instagram usernames, write a function filter_invalid_usernames(usernames) that returns a new list containing only the usernames that are valid (use your validate_username function from Task 2).
print("--------------------------------------------------------------------")

def validate_username(username):
    if len(username) < 6:
        return False

    if not username.isalnum():
        return False

    if username[0].isdigit():
        return False

    return True


def filter_invalid_usernames(usernames):
    valid_usernames = []

    for username in usernames:
        if validate_username(username):
            valid_usernames.append(username)

    return valid_usernames


# List of Instagram usernames
usernames = [
    "Priya123",
    "rahul45",
    "123rahul",
    "Amit@123",
    "Neha2024",
    "abc"
]

print("Valid usernames:", filter_invalid_usernames(usernames))

# task 5: Use ChatGPT or Copilot to generate a Python function that checks if a given string is a valid Indian phone number (should be 10 digits, start with 6-9, and contain only numbers). Test the generated function with three sample inputs and write down if it worked as expected.
print("--------------------------------------------------------------------")
# A valid Indian phone number according to the given rules must:
# Contain exactly 10 digits
# Start with 6, 7, 8, or 9
# Contain numbers only

def is_valid_indian_phone(phone):
    # Check if phone contains exactly 10 digits
    if len(phone) != 10:
        return False

    # Check that phone contains only digits
    if not phone.isdigit():
        return False

    # Check that phone starts with 6, 7, 8, or 9
    if phone[0] not in "6789":
        return False

    return True

# Test with three sample inputs
print("9876543210:", is_valid_indian_phone("9876543210"))
print("5123456789:", is_valid_indian_phone("5123456789"))
print("98765abc10:", is_valid_indian_phone("98765abc10"))
