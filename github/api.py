
import requests

BASE_URL = "https://api.github.com"

HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "GitHub-Terminal-Dashboard"
}


class GitHubAPI:

    def __init__(self, username):
        self.username = username
        self.session = requests.Session()
        self.session.headers.update(HEADERS)

    def request(self, endpoint):

        url = f"{BASE_URL}{endpoint}"

        response = self.session.get(
            url,
            timeout=15
        )

        response.raise_for_status()

        return response.json()

    def get_profile(self):

        return self.request(
            f"/users/{self.username}"
        )

    def get_repositories(self):

        return self.request(
            f"/users/{self.username}/repos"
            "?sort=updated&per_page=100"
        )

    def get_events(self):

        return self.request(
            f"/users/{self.username}/events/public"
            "?per_page=10"
        )

    def close(self):
        self.session.close()
