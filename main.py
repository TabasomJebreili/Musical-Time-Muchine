from bs4 import BeautifulSoup
import requests
from dotenv import load_dotenv
import os
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import pprint

load_dotenv()

access_token_url = os.getenv("OAUTH_TOKEN_URL")
authorize_url = os.getenv("OAUTH_AUTHORIZE_URL")
redirect_url = os.getenv("Redirect_URI")
client_id = os.getenv("CLIENT_ID")
client_secret = os.getenv("CLIENT_SECRET")

date = input("Which year do you want to travel to? Type the date in this format YYYY-MM-DD:")
header = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:131.0) Gecko/20100101 Firefox/131.0"}
LINK = "https://www.billboard.com/charts/hot-100/" + date

response = requests.get(LINK, headers=header)
content = response.text

soup = BeautifulSoup(content, "html.parser")
list_ = [item.get_text() for item in soup.select("li.o-chart-results-list__item h3#title-of-a-story.c-title")]
list_of_songs = [" ".join(item.split()) for item in list_]
print(list_of_songs)

spotify = SpotifyOAuth(client_id=client_id, client_secret=client_secret,
                       redirect_uri=redirect_url, scope="playlist-modify-private")
access_token = spotify.get_access_token()

spotify_client = spotipy.Spotify(oauth_manager=spotify)
user_info = spotify_client.me()
user_id = user_info["id"]


tracks_uri = []
for songs in list_of_songs:
    query_format = f"track: {songs} year: {date.split("-")[0]}"
    results = spotify_client.search(q=query_format, type="track", limit=1)
    if results["tracks"]["items"]:
        track_id = results["tracks"]["items"][0]["uri"]
        tracks_uri.append(track_id)
    else:
        print(f"Track not found on Spotify: {songs}")

playlist = spotify_client.user_playlist_create(user_id, f"{date} Billboard 100", public=False)
playlist_id = playlist["id"]
spotify_client.playlist_add_items(playlist_id, tracks_uri)