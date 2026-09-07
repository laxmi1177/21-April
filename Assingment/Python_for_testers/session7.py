#task 1: Given the string 'Your Zomato order ID is: ZMT12345. Enjoy your meal!', extract only the order ID (e.g., 'ZMT12345') using string slicing and indexing.
print("--------------------------------------------------------------------")

message = 'Your Zomato order ID is: ZMT12345. Enjoy your meal!'

# Find the starting position of the order ID
start = message.index('ZMT')

# Extract the order ID using slicing
order_id = message[start:start + 8]

print("Order ID:", order_id)



#task 2: Take a user's Instagram handle (e.g., '@cool_user123') and display just the username part (without the '@') using string slicing.
print("--------------------------------------------------------------------")

handle = '@cool_user123'

# Slice from index 1 to remove '@'
username = handle[1:]

print("Username:", username)


#task 3: Combine a user's first name and last name into a single display name (e.g., 'Priya' and 'Shah' becomes 'Priya Shah') using string concatenation.
print("--------------------------------------------------------------------")

first_name = "Priya"
last_name = "Shah"

# Concatenate first name and last name
display_name = first_name + " " + last_name
print(display_name)

#task 4:Write a function that takes a Flipkart product title and returns the first 10 characters followed by '...' if the title is longer than 10 characters, otherwise returns the full title.<br><br><em><strong>Hint:</strong> Use string slicing and the len() function.</em>
print("--------------------------------------------------------------------")

def get_display_title(title):
    if len(title) > 10:
        return title[:10] + "..."
    else:
        return title

product_title = "Samsung Galaxy Smartphone"
print("Product Title:", get_display_title(product_title))

#task 5: Given the string 'Paytm-Transaction: Rs.500 credited on 2024-06-18', extract the transaction amount ('Rs.500') and the date ('2024-06-18') using string indexing and slicing.<br><br><em><strong>Hint:</strong> Find the start and end positions of each part before slicing.</em>
print("--------------------------------------------------------------------")

message = 'Paytm-Transaction: Rs.500 credited on 2024-06-18'

# Extract amount
amount_start = message.index('Rs.')
amount_end = message.index(' credited')
amount = message[amount_start:amount_end]

# Extract date
date_start = message.index('2024')
date = message[date_start:date_start + 10]

print("Transaction Amount:", amount)
print("Date:", date)
