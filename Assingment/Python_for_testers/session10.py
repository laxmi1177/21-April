
# task 1: Create a tuple named fav_brands containing the names of 5 clothing brands you see on Myntra, and print the second and last brand from the tuple.
print("--------------------------------------------------------------------")

fav_brands = ("Nike", "Adidas", "Puma", "Levi's", "H&M")
print("Second brand:", fav_brands[1])
print("Last brand:", fav_brands[-1])


# task 2: Write a Python function get_unique_cuisines(restaurants) that takes a list of restaurant cuisines (e.g., ['Italian', 'Chinese', 'Italian', 'Mexican', 'Chinese']) and returns a set of unique cuisines like Zomato shows in its filters.
print("--------------------------------------------------------------------")

def get_unique_cuisines(restaurants):
    return set(restaurants)

cuisines = ['Italian', 'Chinese', 'Italian', 'Mexican', 'Chinese']

unique_cuisines = get_unique_cuisines(cuisines)

print(unique_cuisines)


# task 3: Given a tuple scores = (120, 85, 150, 200, 85, 120), write code to count how many times the score 120 appears in the tuple and print the result.<br><br><em><strong>Hint:</strong> Use the tuple's count() method.</em>
print("--------------------------------------------------------------------")
scores = (120, 85, 150, 200, 85, 120)

count_120 = scores.count(120)

print("120 appears", count_120, "times.")


# task 4: Suppose you have two sets: watched_movies = {'RRR', 'Jawan', 'KGF', 'Pathaan'} and trending_movies = {'Jawan', 'Pathaan', 'Animal', 'Salaar'}. Write code to find and print the movies you have watched that are also trending, like BookMyShow's 'Trending Now' badge.
print("--------------------------------------------------------------------")
watched_movies = {'RRR', 'Jawan', 'KGF', 'Pathaan'}
trending_movies = {'Jawan', 'Pathaan', 'Animal', 'Salaar'}

trending_watched = watched_movies.intersection(trending_movies)

print(trending_watched)


# task 5: Use ChatGPT to generate a Python code snippet that finds all unique hashtags from a list of Instagram post captions, then copy and run the code in your IDE. Paste the output and the exact prompt you used.<br><br><em><strong>Hint:</strong> Your prompt should mention extracting hashtags from a list of strings using sets.</em>
print("--------------------------------------------------------------------")

import re

captions = [
    "Enjoying the weekend! #travel #fun #weekend",
    "Beautiful sunset! #travel #photography",
    "Good vibes only! #fun #positivevibes",
    "Exploring new places! #travel #adventure"
]

hashtags = set()

for caption in captions:
    found_hashtags = re.findall(r'#\w+', caption)
    hashtags.update(found_hashtags)

print("Unique hashtags:", hashtags)
