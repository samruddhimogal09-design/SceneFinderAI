import requests
from config import TMDB_API_KEY

movie_name = "3 Idiots"

url = f"https://api.themoviedb.org/3/search/movie?api_key={TMDB_API_KEY}&query={movie_name}"

response = requests.get(url)

data = response.json()

movie = data["results"][0]

print("Title:", movie["title"])
print("Rating:", movie["vote_average"])
print("Release Date:", movie["release_date"])
print("Overview:", movie["overview"])
print("Poster Path:", movie["poster_path"])