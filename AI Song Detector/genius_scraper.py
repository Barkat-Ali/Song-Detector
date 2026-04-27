import lyricsgenius
import pandas as pd
import time
import re


GENIUS_API_TOKEN = "0eH52Oubxzg834I4FcmNlmSBciup1Fi-G8k6xeSRHDalmbLrKV_B3ebAM0ZKCupc"
genius = lyricsgenius.Genius(
    GENIUS_API_TOKEN,
    skip_non_songs=True,
    excluded_terms=["(Remix)", "(Live)"],
    timeout=30
)


artists = [
    "Taylor Swift", "Eminem", "Adele", "Drake",
    "Billie Eilish", "Ed Sheeran", "The Weeknd",
    "Bruno Mars", "Katy Perry", "Imagine Dragons",

    
    "Arijit Singh", "Atif Aslam", "Shreya Ghoshal",
    "Diljit Dosanjh", "Neha Kakkar", "Rahat Fateh Ali Khan",
     "Sunidhi Chauhan","Badshah",
    "Honey Singh", "Armaan Malik",


    "Justin Bieber", "Rihanna", "Selena Gomez",
    "Coldplay", "Post Malone",
     "Doja Cat", "Sia"
]



songs_per_artist = 20

data = []

for artist_name in artists:
    print(f"Fetching songs for {artist_name}...")
    try:
        artist = genius.search_artist(artist_name, max_songs=songs_per_artist, sort="popularity")
    except Exception as e:
        print(f"Failed to fetch {artist_name}: {e}")
        continue

    for song in artist.songs:
        lyrics = song.lyrics

    
        lyrics = re.sub(r'\n+', ' ', lyrics)
        lyrics = re.sub(r'\r+', '', lyrics)
        lyrics = re.sub(r'\[.*?\]', '', lyrics)  
        lyrics = re.sub(r'\s+', ' ', lyrics).strip() 

        
        data.append({
            "title": song.title.strip(),
            "artist": artist_name.strip(),
            "lyrics": lyrics,
            "url": song.url
        })
    
    
    time.sleep(0.5)


df = pd.DataFrame(data)


df.drop_duplicates(subset=["title", "artist"], inplace=True)


df.to_csv("model/lyrics_dataset.csv", index=False, encoding="utf-8")
print("Clean dataset saved to model/lyrics_dataset_clean.csv")
