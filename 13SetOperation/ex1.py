# Ask user for movies released in year 2025 and store as set. Ask user again for movies watched (any year) and perform following

# Find movies released in 2025 that user has watched
movies_2025 = input("Enter movies released in 2025(list using ,):") 
movie_list = movies_2025.split(",")
print(movie_list)
movie_set = set(movie_list)
print(movie_set)

movie_watched = input("Enter movies you've watched:")
watch_list = movie_watched.split(",")
watch_set = set(watch_list)


watched_2025 = movie_set.intersection(watch_set)
print(f"Movies released in 2025 that user has watched: {watched_2025}")

# Find movies released in 2025 that user has not watched
not_watched = movie_set - watch_set
print(f"Movies that users havenot watched: {not_watched}")

# Find movies watched by user that were not released in 2025
user_watched = watch_set - movie_set
print(f"Movies watched by the user but were not released in 2025: {user_watched}")