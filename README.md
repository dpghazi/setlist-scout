# Setlist Scout

Pulls your Spotify top artists and cross-references them against the Setlist.fm API to surface upcoming and recent live shows — so you don't miss a tour announcement buried in your feed.

## What it does

1. Authenticates with the Spotify API and fetches your top 20 artists (short-term window)
2. Queries the Setlist.fm API for each artist's most recent and upcoming setlists
3. Prints a ranked list of shows with venue, city, date, and a sample setlist

Built this because I kept finding out about concerts two days after they sold out.

## Setup

```bash
git clone https://github.com/dpghazi/setlist-scout
cd setlist-scout
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Add your Spotify and Setlist.fm credentials to .env
python main.py
```

## Environment variables

```
SPOTIFY_CLIENT_ID=
SPOTIFY_CLIENT_SECRET=
SPOTIFY_REDIRECT_URI=http://localhost:8888/callback
SETLISTFM_API_KEY=
```

Get a Setlist.fm API key at [api.setlist.fm](https://api.setlist.fm/docs/1.0/index.html).  
Register a Spotify app at [developer.spotify.com](https://developer.spotify.com/dashboard).

## Example output

```
🎵 Artists in your Spotify top 20 with recent shows:

Bicep
  2024-11-15  Printworks, London, UK
  Setlist: Atlas, Rain, Glue, Aura, Vale, Sundial

Four Tet
  2024-11-02  Fabric, London, UK
  Setlist: (improv) Parallel Lines, Only Human, Lush

Peggy Gou
  2024-10-27  Space Miami, Miami, FL
  Setlist: I Go, Nabi, Lobster Telephone

No upcoming shows found for: Bonobo, Caribou, Floating Points
```

## Stack

- Python 3.11
- [Spotipy](https://spotipy.readthedocs.io/) — Spotify Web API wrapper
- [Setlist.fm REST API](https://api.setlist.fm/docs/1.0/index.html)
- `httpx` for async requests
- `python-dotenv` for config
