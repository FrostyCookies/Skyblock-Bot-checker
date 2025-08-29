import requests
import json

with open("config.json") as f:
    config = json.load(f)

API_KEY = config["hypixel_api_key"]

def fetch_uuid(username: str) -> str | None:
    """Get Mojang UUID from username"""
    url = f"https://api.mojang.com/users/profiles/minecraft/{username}"
    res = requests.get(url)
    if res.status_code == 200:
        return res.json()["id"]
    return None

def fetch_skyblock_profile(username: str):
    """Fetch Skyblock profile data from Hypixel API"""
    uuid = fetch_uuid(username)
    if not uuid:
        return None

    url = f"https://api.hypixel.net/skyblock/profiles?key={API_KEY}&uuid={uuid}"
    res = requests.get(url)
    if res.status_code != 200:
        return None
    
    data = res.json()
    if not data.get("success") or not data.get("profiles"):
        return None

    # Return the most recently active profile
    profiles = sorted(data["profiles"], key=lambda p: p.get("last_save", 0), reverse=True)
    return profiles[0]
