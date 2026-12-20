import os           
import requests

URL = "https://api.github.com/graphql"
CELL = 14   
MARGIN = 10  
RADIUS = [1, 2, 3, 4, 5]   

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

def star_svg(star):
    r = RADIUS[star["level"]]
    return f'<circle cx="{star["x"]}" cy="{star["y"]}" r="{r}" fill="#fff7c2"/>'

def to_svg(stars):
    width = stars[-1]["x"] + MARGIN
    height = MARGIN * 2 + 6 * CELL
    lines = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">']
    lines.append('<rect width="100%" height="100%" fill="#0d1117"/>')
    for star in stars:
        lines.append(star_svg(star))
    lines.append('</svg>')
    return "\n".join(lines)

if __name__ == "__main__":
    token = os.environ["GITHUB_TOKEN"]
    calendar = fetch_calendar("laillavitoria", token)
    stars = to_stars(calendar)
    print(len(stars))
    print(stars[0])
    print(stars[-1])
    svg = to_svg(stars)
    with open("stars.svg", "w", encoding="utf-8") as f:
        f.write(svg)
    print("stars.svg salvo com", len(stars), "estrelas")