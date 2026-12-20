import os           
import requests

URL = "https://api.github.com/graphql"
CELL = 14   
MARGIN = 10  

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
            weekday
          }
        }
      }
    }
  }
}
"""

def fetch_calendar(login, token):
    response = requests.post(
        URL,
        json={"query": QUERY, "variables": {"login": login}},
        headers={"Authorization": "bearer " + token},
    )
    response.raise_for_status()
    data = response.json()
    return data["data"]["user"]["contributionsCollection"]["contributionCalendar"]

def level(count):
    if count == 0:
        return 0
    elif count <= 2:
        return 1
    elif count <= 6:
        return 2
    elif count <= 12:
        return 3
    else:
        return 4

def to_stars(calendar):
    stars = []
    for week_index, week in enumerate(calendar["weeks"]):
        for day in week["contributionDays"]:
            star = {
                "x": MARGIN + week_index * CELL,
                "y": MARGIN + day["weekday"] * CELL,
                "level": level(day["contributionCount"]),
            }
            stars.append(star)
    return stars

if __name__ == "__main__":
    token = os.environ["GITHUB_TOKEN"]
    calendar = fetch_calendar("laillavitoria", token)
    stars = to_stars(calendar)
    print(len(stars))
    print(stars[0])
    print(stars[-1])