import os
import httpx
from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyOAuth

load_dotenv()

SETLISTFM_API_KEY = os.getenv("SETLISTFM_API_KEY")
SETLISTFM_BASE = "https://api.setlist.fm/rest/1.0"

def get_top_artists():
    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
        client_id=os.getenv("SPOTIFY_CLIENT_ID"),
        client_secret=os.getenv("SPOTIFY_CLIENT_SECRET"),
        redirect_uri=os.getenv("SPOTIFY_REDIRECT_URI"),
        scope="user-top-read",
    ))
    results = sp.current_user_top_artists(limit=20, time_range="short_term")
    return [item["name"] for item in results["items"]]


def get_setlists(artist_name: str) -> list[dict]:
    headers = {
        "x-api-key": SETLISTFM_API_KEY,
        "Accept": "application/json",
    }
    resp = httpx.get(
        f"{SETLISTFM_BASE}/search/setlists",
        headers=headers,
        params={"artistName": artist_name, "p": 1},
        timeout=10,
    )
    if resp.status_code != 200:
        return []
    data = resp.json()
    return data.get("setlist", [])[:3]


def format_setlist(setlist: dict) -> str:
    event = setlist.get("event", {})
    venue = setlist.get("venue", {})
    city = venue.get("city", {}).get("name", "?")
    country = venue.get("city", {}).get("country", {}).get("name", "")
    venue_name = venue.get("name", "?")
    date = setlist.get("eventDate", "?")
    songs = []
    for s in setlist.get("sets", {}).get("set", []):
        songs += [song.get("name", "") for song in s.get("song", [])]
    song_str = ", ".join(songs[:6]) if songs else "(no setlist recorded)"
    return f"  {date}  {venue_name}, {city}, {country}\n  Setlist: {song_str}"


def main():
    print("Fetching your Spotify top artists...\n")
    artists = get_top_artists()
    found, not_found = [], []

    for artist in artists:
        setlists = get_setlists(artist)
        if setlists:
            found.append((artist, setlists))
        else:
            not_found.append(artist)

    print("🎵 Artists in your Spotify top 20 with recent shows:\n")
    for artist, setlists in found:
        print(artist)
        for s in setlists:
            print(format_setlist(s))
        print()

    if not_found:
        print(f"No recent shows found for: {', '.join(not_found)}")


if __name__ == "__main__":
    main()
