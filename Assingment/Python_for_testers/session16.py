# 1. Write a Python function check_cart_total that takes a list of item prices and returns the total. If any item price is negative, raise a ValueError with the message 'Invalid price in cart'.
print("--------------------------------------------------------------------")
def check_cart_total(prices):
    total = 0

    for price in prices:
        if price < 0:
            raise ValueError("Invalid price in cart")
        total = total + price

    return total


try:
    prices = [100, 200, 300]
    print("Total:", check_cart_total(prices))
except ValueError as e:
    print(e)

# 2. Simulate a Flipkart-style product search: write a function search_products that takes a list of product names and a search term. If the search term is empty, raise an Exception with the message 'Search term required'; otherwise, return matching products.<br><br><em><strong>Hint:</strong> Use try-except to handle the exception and print a user-friendly message.</em>
print("--------------------------------------------------------------------")
def search_products(products, search_term):
    if search_term == "":
        raise Exception("Search term required")

    result = []

    for product in products:
        if search_term.lower() in product.lower():
            result.append(product)

    return result


try:
    products = ["Laptop", "Mobile Phone", "Headphones", "Keyboard"]

    search_term = input("Enter product: ")

    print(search_products(products, search_term))

except Exception as e:
    print(e)

# 3. Given the following buggy code, fix it so that it handles division by zero and prints 'Cannot divide by zero' instead of crashing:<br><br>def calculate_discount(price, discount):<br> return price / discount<br>print(calculate_discount(1000, 0))<br><br><em><strong>Hint:</strong> Use try-except to catch ZeroDivisionError.</em>
print("--------------------------------------------------------------------")
def calculate_discount(price, discount):
    try:
        return price / discount
    except ZeroDivisionError:
        print("Cannot divide by zero")


print(calculate_discount(1000, 0))

# 4. Build a function get_user_profile that takes a username and returns a fake profile dictionary. If the username is not found in a predefined list, handle the exception and print 'User not found on Instagram'.
print("--------------------------------------------------------------------")
def get_user_profile(username):
    users = {
        "laxmi": {"followers": 1000, "posts": 20},
        "amit": {"followers": 2000, "posts": 30},
        "riya": {"followers": 1500, "posts": 25}
    }

    if username not in users:
        raise Exception("User not found")

    return users[username]


try:
    profile = get_user_profile("laxmi")
    print(profile)

except Exception:
    print("User not found on Instagram")

# 5. Use ChatGPT or Copilot to generate a Python code snippet that reads a list of numbers from the user and prints their sum, but gracefully handles invalid (non-numeric) input using exception handling. Paste the code you got and mention which AI tool you used.
print("--------------------------------------------------------------------")
try:
    numbers = input("Enter numbers separated by space: ").split()

    numbers = [int(num) for num in numbers]

    print("Sum:", sum(numbers))

except ValueError:
    print("Invalid input. Please enter numbers only.")
    