# 1. Write a Python script that reads a list of song names from a text file called songs.txt and prints each song name with its line number, like a Spotify playlist.
print("--------------------------------------------------------------------")
file = open("songs.txt", "r")

line_number = 1

for song in file:
    print(line_number, song.strip())
    line_number = line_number + 1

file.close()

# 2. Create a Python program that saves your 5 favorite food items and their ratings (out of 5) as a JSON file named my_food_ratings.json, then loads the file and prints each item with its rating.
print("--------------------------------------------------------------------")
import json

food_ratings = {
    "Pizza": 5,
    "Burger": 4,
    "Pasta": 5,
    "Dosa": 4,
    "Biryani": 5
}

# Save data into JSON file
with open("my_food_ratings.json", "w") as file:
    json.dump(food_ratings, file)

# Load data from JSON file
with open("my_food_ratings.json", "r") as file:
    data = json.load(file)

for food, rating in data.items():
    print(food, ":", rating, "/ 5")

# 3. Given a string containing a mix of hashtags and usernames like an Instagram caption (e.g., 'Loving the vibes! #summer @friend1 #fun @friend2'), use Python's re module to extract all hashtags and all usernames separately and print them.<br><br><em><strong>Hint:</strong> Hashtags start with #, usernames start with @.</em>
print("--------------------------------------------------------------------")
import re

caption = "Loving the vibes! #summer @friend1 #fun @friend2"

hashtags = re.findall(r"#\w+", caption)
usernames = re.findall(r"@\w+", caption)

print("Hashtags:", hashtags)
print("Usernames:", usernames)

# 4. Modify the following code so that it only prints email addresses ending with '.in' from a list of emails using regex:<br><br>emails = ['user1@gmail.com', 'friend@yahoo.in', 'test123@outlook.in', 'hello@company.com']<br><br><em><strong>Constraint:</strong> Use the re module and avoid using list comprehensions for filtering.</em>
print("--------------------------------------------------------------------")
import re

emails = [
    "user1@gmail.com",
    "friend@yahoo.in",
    "test123@outlook.in",
    "hello@company.com"
]

pattern = r"^[\w.-]+@[\w.-]+\.in$"

for email in emails:
    if re.match(pattern, email):
        print(email)

# 5. Use ChatGPT or Copilot to generate a Python regex pattern that matches valid Indian phone numbers (starting with 7, 8, or 9 and exactly 10 digits). Test the pattern by checking three sample numbers and print whether each is valid.
print("--------------------------------------------------------------------")
import re

pattern = r"^[789]\d{9}$"

numbers = [
    "9876543210",
    "8123456789",
    "6123456789"
]

for number in numbers:
    if re.match(pattern, number):
        print(number, "is valid")
    else:
        print(number, "is invalid")