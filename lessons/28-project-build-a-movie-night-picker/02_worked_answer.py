movies = [
    {"title": "Mad Max: Fury Road", "genre": "action", "minutes": 120},
    {"title": "Die Hard", "genre": "action", "minutes": 132},
    {"title": "The Dark Knight", "genre": "action", "minutes": 146},
    {"title": "Speed", "genre": "thriller", "minutes": 116},
    {"title": "The Matrix", "genre": "sci-fi", "minutes": 136},
]

def read_minutes():
    while True:
        try:
            minutes = int(input("How many minutes do you have? "))
        except ValueError:
            print("Enter a whole number, such as 140.")
            continue
        if minutes <= 0:
            print("Enter more than zero minutes.")
            continue
        return minutes

def find_movies(catalog, genre, available):
    matches = []
    for movie in catalog:
        if movie["genre"] == genre and movie["minutes"] <= available:
            matches.append(movie)
    return matches

def movie_length(movie):
    return movie["minutes"]

def main():
    genre = input("Category (action, thriller, sci-fi): ").strip().lower()
    available = read_minutes()
    matches = find_movies(movies, genre, available)
    if len(matches) == 0:
        print("No movies match this category and time limit.")
        return
    ordered = sorted(matches, key=movie_length)
    for number, movie in enumerate(ordered, start=1):
        print(f"{number}. {movie['title']} - {movie['minutes']} minutes")

movies.append({"title": "Taken", "genre": "action", "minutes": 94})
for limit in [120, 93]:
    matches = sorted(find_movies(movies, "action", limit), key=movie_length)
    if len(matches) == 0:
        print("No movies match this category and time limit.")
    else:
        for number, movie in enumerate(matches, start=1):
            print(f"{number}. {movie['title']} - {movie['minutes']} minutes")
