import requests

TOKEN = 'YOUR_API_TOKEN'  # kendi token'ını buraya koy
USERNAME = 'username'

headers = {
    'Authorization': f'token {TOKEN}'
}

def get_following(username):
    url = f'https://api.github.com/users/{username}/following'
    following = []
    while url:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()
        following.extend([user['login'] for user in data])
        # Pagination handling
        url = response.links.get('next', {}).get('url')
    return following

def get_followers(username):
    url = f'https://api.github.com/users/{username}/followers'
    followers = []
    while url:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()
        followers.extend([user['login'] for user in data])
        # Pagination handling
        url = response.links.get('next', {}).get('url')
    return followers

following = get_following(USERNAME)
followers = get_followers(USERNAME)

not_following_back = set(following) - set(followers)

print("Seni takip etmeyen kullanıcılar:")
for user in not_following_back:
    print(user)
