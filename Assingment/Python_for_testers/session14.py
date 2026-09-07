# 1.Create a list of the prices of 5 food items as integers, then use a list comprehension to generate a new list that adds 18% GST to each price and print the result.
print("--------------------------------------------------------------------")
prices = [100, 200, 150, 250, 300]

gst_prices = [price + (price * 18 / 100) for price in prices]

print(gst_prices)
# 2. Given a list of usernames from an Instagram-like app, use a list comprehension to create a new list containing only those usernames that start with the letter 'a' or 'A'.
print("--------------------------------------------------------------------")
usernames = ["Amit", "rahul", "Anjali", "riya", "aman", "Kiran"]

result = [name for name in usernames if name.startswith(("a", "A"))]

print(result)
# 3. Write a list comprehension that takes a list of cricket scores and produces a list of strings where each score above 50 is labeled as 'Half-century' and scores 50 or below are labeled as 'Below Fifty'.<br><br><em><strong>Hint:</strong> Use a conditional expression inside the list comprehension.</em>
print("--------------------------------------------------------------------")
scores = [45, 60, 72, 30, 50, 80]

result = ["Half-century" if score > 50 else "Below Fifty" for score in scores]

print(result)
# 4.Given a nested list where each sublist contains the ratings (1-5) for a Zomato restaurant from different users, use a nested list comprehension to flatten the list and filter out all ratings below 3.
print("--------------------------------------------------------------------")
ratings = [
    [5, 4, 2],
    [3, 1, 5],
    [4, 2, 3]
]

result = [rating for row in ratings for rating in row if rating >= 3]

print(result)
# 5.Use ChatGPT or Copilot to help you write a list comprehension that, given a list of product names from Flipkart, returns a new list with the names in uppercase but only if the name is longer than 6 characters. Paste your prompt and the AI's suggested code along with your final working code.
print("--------------------------------------------------------------------")
products = ["Laptop", "Mobile", "Headphones", "Keyboard", "Mouse", "Smartwatch"]

result = [name.upper() for name in products if len(name) > 6]

print(result)
