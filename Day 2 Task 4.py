# Day 2 (second half) - Task 2 : .env, timeouts and error handling
# name : <Abinesh K>

import json
import os

import requests
from dotenv import load_dotenv

load_dotenv()                      # reads the .env file in this folder
MY_KEY = os.getenv("API_KEY")

if MY_KEY is None:
    print("No API_KEY found - make a .env file with  API_KEY=demo-key-123")
    raise SystemExit


def send_key_to_server():
    try:
        resp = requests.get(
            "https://httpbin.org/headers",
            headers={"X-API-Key": MY_KEY},
            timeout=5,
        )
        resp.raise_for_status()
        info = resp.json()

        # response looks like {"headers": {...}}, and httpbin spells the
        # header as X-Api-Key, so I dig in with .get() instead of []
        got = info.get("headers", {}).get("X-Api-Key")
        print("Server received key:", got)

        with open("result.json", "w") as fh:
            json.dump({"key_seen_by_server": got, "raw": info}, fh, indent=2)

    except requests.exceptions.Timeout:
        print("The request took too long, try again")
    except requests.exceptions.ConnectionError:
        print("Cannot connect - check the internet")


def slow_call():
    try:
        requests.get("https://httpbin.org/delay/10", timeout=3)
    except requests.exceptions.Timeout:
        print("Timeout after 3 seconds: please try again")
    except requests.exceptions.ConnectionError:
        print("Cannot connect - check the internet")


def broken_server_call():
    try:
        resp = requests.get("https://httpbin.org/status/500", timeout=5)
        resp.raise_for_status()     # a 500 is not an exception by itself, this makes it one
    except requests.exceptions.HTTPError:
        print("Server error 500 handled")
    except requests.exceptions.Timeout:
        print("The request took too long, try again")
    except requests.exceptions.ConnectionError:
        print("Cannot connect - check the internet")


# Bonus: try again when the server is slow, but only 3 times
def safe_get(url):
    for attempt in range(1, 4):
        try:
            return requests.get(url, timeout=3)
        except requests.exceptions.Timeout:
            print(f"  attempt {attempt}/3 timed out")
    print("  giving up, server too slow")
    return None


send_key_to_server()
slow_call()
broken_server_call()

print("\n-- bonus: safe_get --")
ok = safe_get("https://httpbin.org/get")
if ok:
    print("  worked, status", ok.status_code)
safe_get("https://httpbin.org/delay/10")