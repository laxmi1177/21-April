
# task 1: Create a Python list called playlist containing the names of your 5 favorite songs as strings and print the entire list.
print("--------------------------------------------------------------------")

playlist = ["Tum Hi Ho","Kesariya","Perfect","Shape of You","Apna Bana Le"]
print("My Playlist:", playlist)


# task 2: Write a function add_to_cart(cart, item) that takes a shopping cart list and an item name, adds the item to the cart, and returns the updated cart. Test it by adding 'T-shirt', 'Shoes', and 'Watch' to an empty cart and print the result.
print("--------------------------------------------------------------------")

def add_to_cart(cart, item):
    cart.append(item)
    return cart
# Create an empty cart
cart = []
# Add items to the cart
add_to_cart(cart, "T-shirt")
add_to_cart(cart, "Shoes")
add_to_cart(cart, "Watch")

print("Shopping Cart:", cart)

# task 3: Given a list of Zomato order prices: [199, 349, 120, 499, 220], write Python code to calculate and print the total bill amount.
print("--------------------------------------------------------------------")

prices = [199, 349, 120, 499, 220]
total = sum(prices)
print("Total Bill Amount:", total)


# task 4: Build a function remove_duplicates(usernames) that takes a list of Instagram usernames and returns a new list with duplicates removed, preserving the original order.<br><br><em><strong>Hint:</strong> Use a loop and a temporary list to track seen usernames.</em>
print("--------------------------------------------------------------------")

def remove_duplicates(usernames):
    unique_usernames = []

    for username in usernames:
        if username not in unique_usernames:
            unique_usernames.append(username)

    return unique_usernames


# Test the function
usernames = [
    "priya123",
    "rahul456",
    "priya123",
    "neha789",
    "rahul456",
    "amit123"
]

result = remove_duplicates(usernames)

print("Original List:", usernames)
print("List Without Duplicates:", result)

# task 5: Use ChatGPT to generate Python code that finds the second highest number in a list of IPL scores, then test the code with the list [45, 120, 67, 120, 88, 67]. Paste the generated code and your test output.
print("--------------------------------------------------------------------")

def second_highest(scores):
    # Remove duplicate scores
    unique_scores = list(set(scores))

    # Sort the scores in descending order
    unique_scores.sort(reverse=True)

    # Return the second highest score
    return unique_scores[1]


# IPL scores
scores = [45, 120, 67, 120, 88, 67]

result = second_highest(scores)

print("IPL Scores:", scores)
print("Second Highest Score:", result)
