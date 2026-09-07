# task 1: Write a Python script that prints each item in the list ['Zomato', 'Swiggy', 'Flipkart', 'Myntra'] on a new line using a for loop.

items = ['Zomato', 'Swiggy', 'Flipkart', 'Myntra']

for item in items:
    print(item)

# task 2: Create a program that uses a for loop and the range() function to print all even numbers from 2 to 20 inclusive.

for number in range(2, 21, 2):
    print(number)

# task 3:Given a list of cricket scores: [45, 67, 23, 89, 100], use a for loop to calculate and print the total score.
scores = [45, 67, 23, 89, 100]

total = 0

for score in scores:
    total = total + score

print("Total score:", total)

# task 4: Build a script that takes a user's name as input and prints a welcome message 5 times using a for loop with range().<br><br><em><strong>Hint:</strong> Use input() to get the name and range(5) in your loop.</em>
name = input("Enter your name: ")

for i in range(5):
    print("Welcome", name)


# task 5: Use a nested for loop to print a pattern of stars forming a right-angled triangle with 4 rows (like the rating stars you see on Zomato).<br><br><em><strong>Constraint:</strong> Only use for loops and range(), no string multiplication.</em>

for i in range(1, 5):
    for j in range(i):
        print("*", end=" ")
    print()
