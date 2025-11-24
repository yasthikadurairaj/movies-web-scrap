import requests
import pandas as pd

API_KEY = ""   # Replace with your OMDb API key

# Top 50 IMDb Movies (Pre-loaded list)
movies = [
    "The Shawshank Redemption", "The Godfather", "The Dark Knight",
    "The Godfather Part II", "12 Angry Men", "Schindler's List",
    "The Lord of the Rings: The Return of the King", "Pulp Fiction",
    "The Lord of the Rings: The Fellowship of the Ring", "The Good, the Bad and the Ugly",
    "Forrest Gump", "Fight Club", "Inception", "The Lord of the Rings: The Two Towers",
    "Star Wars: Episode V - The Empire Strikes Back", "The Matrix", "Goodfellas",
    "One Flew Over the Cuckoo's Nest", "Se7en", "Seven Samurai",
    "It's a Wonderful Life", "The Silence of the Lambs", "City of God",
    "Saving Private Ryan", "Interstellar", "Life Is Beautiful",
    "Spirited Away", "The Green Mile", "Star Wars: Episode IV - A New Hope",
    "Terminator 2: Judgment Day", "Back to the Future", "The Pianist",
    "Psycho", "Parasite", "Gladiator", "Leon: The Professional",
    "The Departed", "The Lion King", "The Prestige", "Whiplash",
    "The Usual Suspects", "The Intouchables", "The Dark Knight Rises",
    "Harakiri", "The Lives of Others", "Oldboy", "Alien", "Memento"
]

result = []

for movie in movies:
    url = f"http://www.omdbapi.com/?t={movie}&apikey={API_KEY}"
    response = requests.get(url).json()

    if response.get("Response") == "True":
        result.append({
            "Title": response.get("Title"),
            "Year": response.get("Year"),
            "Rating": response.get("imdbRating"),
            "Genre": response.get("Genre"),
            "Director": response.get("Director"),
            "Actors": response.get("Actors"),
            "Plot": response.get("Plot")
        })
    else:
        result.append({
            "Title": movie,
            "Year": "N/A",
            "Rating": "N/A",
            "Genre": "N/A",
            "Director": "N/A",
            "Actors": "N/A",
            "Plot": "N/A"
        })

df = pd.DataFrame(result)
df.to_csv("imdb_top50_movies.csv", index=False)

print("Top 50 IMDb Movies saved as imdb_top50_movies.csv!")
