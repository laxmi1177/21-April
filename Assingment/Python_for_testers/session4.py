# task-1-------------------------------------------
likes = int(input("Enter number of likes: "))
comments = int(input("Enter number of comments: "))

if likes > 1000 and comments > 100:
    print("Trending")
else:
    print("Not Trending")

# task-2-------------------------------------------
price = float(input("Enter original price: "))
discount = float(input("Enter discount percentage: "))

discount_amount = price * discount / 100
final_price = price - discount_amount

print("Discount Amount:", discount_amount)
print("Final Price:", final_price)

# task-3-------------------------------------------            
total_amount = float(input("Enter order amount: "))

if total_amount >= 299:
    print("Free Delivery")
else:
    print("Delivery Charges Apply")


# task-4------------------------------------------- 
balance = float(input("Enter Paytm wallet balance: "))
amount = float(input("Enter payment amount: "))

if balance >= amount:
    print("Payment Successful")
else:
    print("Insufficient Balance") 



# task-5------------------------------------------- 
runs = int(input("Enter player's runs: "))
strike_rate = float(input("Enter strike rate: "))

if runs > 50 and strike_rate > 120:
    print("Excellent")
elif runs > 30 and strike_rate > 100:
    print("Good")
else:
    print("Needs Improvement")
