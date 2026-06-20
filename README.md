# The Movie Tracker

`The Movie Tracker` is a beginner-friendly Streamlit app for tracking movies and shows in a personal local watchlist.

Version 1 focuses on simple building blocks:

- Search movies and shows with `trakt.py`
- View discovery sections from Trakt trending and popular data
- Save your own tracker items locally in `tracker.json`
- Mark items as `suggested`, `watching`, or `watched`
- Keep a clean visual layout with fallback poster cards when no image exists

## What This Project Uses

- Python
- Streamlit
- `trakt.py`
- `python-dotenv`
- Local JSON storage

This project does not use Django yet.
This project does not use authentication yet.
This project does not use Trakt OAuth yet.

## Current Features

- Home page with:
  - `Currently Watching`
  - `Suggested To Watch`
  - `Previously Watched`
- Search page with poster-style result cards
- Local status actions:
  - Add Suggested
  - Add Watching
  - Add Watched
  - Move between statuses
  - Delete from tracker
- Auto-created `tracker.json` storage
- Defensive Trakt normalization so missing fields do not crash the app
- Friendly empty states and error messages

## Project Structure

```txt
movie_tracker/
│
├── app.py
├── trakt_service.py
├── storage.py
├── ui_components.py
├── styles.py
├── tracker.json
├── .env.example
├── .env.local
├── .gitignore
└── requirements.txt
```

## File Overview

- `app.py`
  Main Streamlit app. Handles session state, page flow, search, and home sections.

- `trakt_service.py`
  Configures Trakt and provides search, trending, popular, and normalization helpers.

- `storage.py`
  Loads, saves, updates, deletes, and filters items in `tracker.json`.

- `ui_components.py`
  Reusable UI helpers for the header, stats, cards, grids, and action buttons.

- `styles.py`
  Contains the Streamlit CSS for the layout and fallback poster cards.

- `tracker.json`
  Local storage for your personal tracker items.

## Setup

1. Create and activate your virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Add your Trakt credentials.

Use these environment variables:

```env
TRAKT_CLIENT_ID=your_client_id_here
TRAKT_CLIENT_SECRET=your_client_secret_here
```

## Important Env Note

The ideal setup is a `.env` file, but this repo already has a `.env/` virtualenv directory right now.

Because of that, this project includes:

- `.env.example`
- `.env.local`

For the current repo layout, put your real credentials in `.env.local`.

If you later rename or remove the `.env/` folder, you can switch to a normal `.env` file and the app will still load it.

## Run The App

```bash
streamlit run app.py
```

## How The Tracker Works

- Search results come from Trakt
- Personal tracker data is saved locally in `tracker.json`
- Duplicate items are prevented using `trakt_id + type`
- Allowed statuses are:
  - `suggested`
  - `watching`
  - `watched`

On the home page:

- `Currently Watching` shows local items with status `watching`
- `Suggested To Watch` shows local items with status `suggested`
- `Previously Watched` shows local items with status `watched`

If the local suggested list is empty, the app shows discovery rows from Trakt so you can quickly add something.

## Fallback Card Design

Trakt may not always provide poster images.

To keep the layout visually strong, the UI uses fallback poster-style cards with:

- dark gradient background
- title
- year
- type badge
- rating badge
- overview snippet

This keeps the app usable without relying on scraped posters or third-party image hotlinks.

## Requirements

`requirements.txt` contains:

```txt
streamlit
trakt.py
python-dotenv
```

## Notes For Future Versions

- Add detail page for movies and shows
- Add genre pills and richer metadata
- Add seasons and episodes placeholder for shows
- Add Trakt OAuth later
- Consider Django only after the local Streamlit version feels solid
