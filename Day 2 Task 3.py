# Day 2 (second half) - Task 1 : REST calls with the requests library
# name : <Abinesh K>

import requests

SITE = "https://jsonplaceholder.typicode.com"


def explain_status(code):
    # plain english for the codes the question asked about
    messages = {
        200: "OK",
        201: "Created",
        400: "Bad request",
        401: "Unauthorized",
        404: "Not found",
        500: "Server error",
    }
    return messages.get(code, "Unknown status")


def print_first_users(how_many=5):
    resp = requests.get(SITE + "/users", timeout=5)
    for u in resp.json()[:how_many]:
        print(f"{u['id']} - {u['name']} - {u['email']}")


def create_post():
    body = {"title": "hello api", "body": "my first post from python", "userId": 1}
    resp = requests.post(SITE + "/posts", json=body, timeout=5)
    print(f"POST: {resp.status_code}, id: {resp.json()['id']}")


def update_and_delete_post():
    # PUT sends the whole post again, PATCH sends only what changed
    full_post = {"id": 1, "title": "new title", "body": "new body", "userId": 1}
    put_resp = requests.put(SITE + "/posts/1", json=full_post, timeout=5)
    patch_resp = requests.patch(SITE + "/posts/1", json={"title": "tiny change"}, timeout=5)
    del_resp = requests.delete(SITE + "/posts/1", timeout=5)
    print(f"PUT: {put_resp.status_code} | PATCH: {patch_resp.status_code} | DELETE: {del_resp.status_code}")


def look_for_missing_post():
    resp = requests.get(SITE + "/posts/9999", timeout=5)
    print(f"GET /posts/9999 -> {resp.status_code} {explain_status(resp.status_code)}")


try:
    print_first_users()
    create_post()
    update_and_delete_post()
    look_for_missing_post()
except requests.exceptions.RequestException as problem:
    print("something went wrong while calling the API:", problem)

# checking my explain_status function for every code in the question
print("\n-- explain_status test --")
for c in [200, 201, 400, 401, 404, 500]:
    print(c, "=", explain_status(c))