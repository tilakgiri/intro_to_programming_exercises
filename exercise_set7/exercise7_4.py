movie1 = {
    "name": "Casablanca",
    "year": 1942
}

movie2 = {
    "name": "Forrest Gump",
    "year": 1994
}

movie3 = {
    "name": "Avatar",
    "year": 2009
}

movie4 = {
    "name": "Blade Runner 2049",
    "year": 2017
}

movie5 = {
    "name": "Into The Wild",
    "year": 2007
}

movie6 = {
    "name": "La La Land",
    "year": 2016
}

movies = [movie1, movie2, movie3, movie4, movie5, movie6]

old_movies = []
new_movies = []

for movie in movies:
    year = movie["year"]
    if year <= 2000:
        old_movies.append(movie)
    else:
        new_movies.append(movie)

print(f"These movies have been released in year 2000 or later:")
new_names_list = []
new_name_list = []
for movie in new_movies:
    new_names_list.append(movie["name"])
    new_name_list = (", ".join(new_names_list))
print(f"{new_name_list}\n")


print(f"These movies have been released before the year 2000:")
old_names_list = []
old_name_list = []
for movie in old_movies:
    old_names_list.append(movie["name"])
    old_name_list = (", ".join(old_names_list))
print(old_name_list)