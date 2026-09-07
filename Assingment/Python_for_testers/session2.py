# task-1----------------------------------------------

# Declare Variable:
name = "laxmi"
age  = 21
city = 'navsari'
favorite_food = "pizza"
spotify_subscription = False

# Print value and data type:
print(name,type(name))

print(age,type(age))
print(city,type(city))

print(favorite_food,type(favorite_food))

print(spotify_subscription,type(spotify_subscription))

# task-2----------------------------------------------

# Variables
resturant_name = "pizza place"
item_count = 3
total_price = 450.5
is_veg = True
delivery_time_minuts = 30

# print oder summery
print("Odered",item_count,"Item from",resturant_name +".", end=" " )
print("Total" + str(total_price) + ".", end=" ")
print("Veg", is_veg, end=". ")
print( "Delivery" , delivery_time_minuts, "min.")


# task-3-------------------------------------------

# Take input
followers = int(input("Enter number of followers: "))
posts  = int(input("Enter number of posts: " ))

# Print messege
print("You have", followers, "Followers and", posts, "posts.")


# task-4--------------------------------------------

# variable
product_price = "499"
discount = 50
is_flash_sale = "True"
# Type conversion
product_price = int(product_price)
is_flash_sale = bool(is_flash_sale)
#calculate final price
finaly_price = product_price - discount
# print results
print("Product Price", product_price)
print("Discount:", discount)
print("Flash sale:", is_flash_sale)
print("Final Price:", finaly_price)