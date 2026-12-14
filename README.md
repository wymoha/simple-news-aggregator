# Simple News Aggregator

A simple news aggregator that pulls articles from the [GNews API](https://gnews.io) and prints their titles. The goal is to send them to a Discord webhook.

## Setup

1. Install Python 3 and the libraries:
   ```
   pip install requests python-dotenv
   ```
2. Get a free API key at [gnews.io](https://gnews.io).
3. Create a file called `.env` in the project folder and put your key in it:
   ```
   API_KEY=your_key_here
   ```
   `.env` is listed in `.gitignore`, so your key never ends up on GitHub.

## Run

```
python stockproject.py
```

The script fetches the latest articles and prints each title, one every 5 seconds. Stop it with `Ctrl+C`.

## Status

Work in progress:
- [ ] Post articles to a Discord webhook
- [ ] Search with the finance keywords in `keywords` (the search term is still fixed to "Google")
- [ ] Skip articles already shown (`seen` is set up but not used yet)
