import requests

API_URL = "https://jsonplaceholder.typicode.com/users"

def fetch_users():
    response = requests.get(API_URL, timeout=5)
    response.raise_for_status()
    return response.json()

if __name__ == "__main__":
    users = fetch_users()
    print(f"Fetched {len(users)} users")

    for user in users:
        print(f"{user['name']} - {user['email']}")
