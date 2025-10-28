# action.py
"""
Action Layer
Uses Serper API for search, news, and place lookup.
"""

import os
from dotenv import load_dotenv
import requests

load_dotenv()

SERPER_API_KEY = os.getenv("SERPER_API_KEY")
if not SERPER_API_KEY:
    raise EnvironmentError("❌ SERPER_API_KEY not set.")

def serper_search(query: str, num: int = 10):
    url = "https://google.serper.dev/search"
    headers = {"X-API-KEY": SERPER_API_KEY}
    data = {"q": query, "num": num}
    resp = requests.post(url, headers=headers, json=data, timeout=15)
    resp.raise_for_status()

    out = []
    for item in resp.json().get("organic", [])[:num]:
        out.append({
            "title": item.get("title", ""),
            "url": item.get("link", ""),
            "snippet": item.get("snippet", "")
        })
    return out

def run_all_tools(queries: dict):
    outputs = {}
    for name, query in queries.items():
        outputs[name] = serper_search(query, num=8)
    return outputs
