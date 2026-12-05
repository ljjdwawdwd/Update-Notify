import json
import os
import requests

webhook = os.environ["WEBHOOK"]
user_id = "1320412816624320564"

with open("games.json") as f:
    games = json.load(f)

try:
    with open("state.json") as f:
        state = json.load(f)
except FileNotFoundError:
    state = {}

for name, place_id in games.items():
    try:
        r = requests.get(
            f"https://apis.roblox.com/universes/v1/places/{place_id}/universe",
            timeout=15,
        )
        universe_id = r.json()["universeId"]
        r = requests.get(
            "https://games.roblox.com/v1/games",
            params={"universeIds": universe_id},
            timeout=15,
        )
        updated = r.json()["data"][0]["updated"]
    except Exception:
        continue

    if name in state and state[name] != updated:
        requests.post(
            webhook,
            json={
                "content": f"<@{user_id}> **{name}** just got an update\nhttps://www.roblox.com/games/{place_id}",
                "allowed_mentions": {"users": [user_id]},
            },
            timeout=15,
        )
    state[name] = updated

with open("state.json", "w") as f:
    json.dump(state, f, indent=2)
