
import json
import os
import urllib.request
from pathlib import Path

USERNAME = "SleepyBeast457"
TOKEN = os.environ["GH_TOKEN"]

query = """
query($login: String!) {
  user(login: $login) {
    repositories(
      privacy: PUBLIC,
      ownerAffiliations: OWNER
    ) {
      totalCount
    }

    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions

      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            contributionCount
          }
        }
      }
    }
  }
}
"""

request = urllib.request.Request(
    "https://api.github.com/graphql",
    data=json.dumps({
        "query": query,
        "variables": {"login": USERNAME}
    }).encode("utf-8"),
    headers={
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json",
        "User-Agent": "Retro-Profile"
    }
)

with urllib.request.urlopen(request, timeout=30) as response:
    result = json.load(response)

if result.get("errors"):
    raise RuntimeError(result["errors"])

user = result["data"]["user"]
activity = user["contributionsCollection"]
calendar = activity["contributionCalendar"]

stats = [
    ("COMMITS", activity["totalCommitContributions"]),
    ("PUBLIC REPOS", user["repositories"]["totalCount"]),
    ("PULL REQUESTS", activity["totalPullRequestContributions"]),
    ("CONTRIBUTIONS", calendar["totalContributions"])
]

svg = [
    '<svg xmlns="http://www.w3.org/2000/svg" '
    'width="800" height="310" viewBox="0 0 800 310">',

    '<rect width="800" height="310" fill="#080E0B"/>',

    '<rect x="12" y="12" width="776" height="286" '
    'fill="none" stroke="#26432E"/>',

    '<g font-family="monospace">',

    '<text x="30" y="40" fill="#FFD866" font-size="18">'
    '01 ▸ PERFORMANCE RECORD</text>'
]

for i, (label, value) in enumerate(stats):

    x = 30 + i * 187

    svg.append(f'''
        <rect x="{x}" y="60"
              width="175" height="95"
              fill="#14251A" stroke="#34533D"/>

        <text x="{x + 87.5}" y="85"
              text-anchor="middle"
              font-size="12"
              fill="#C9D1D9">{label}</text>

        <text x="{x + 87.5}" y="130"
              text-anchor="middle"
              font-size="32"
              font-weight="bold"
              fill="#39FF14">{value}</text>
    ''')

svg.append('''
    <text x="30" y="185"
          font-size="16" fill="#FFD866">
        02 ▸ ACTIVITY RECORD
    </text>
''')

# Contribution heatmap
colors = [
    "#14251A",
    "#0E4429",
    "#006D32",
    "#26A641",
    "#39FF14"
]

for week_index, week in enumerate(calendar["weeks"]):
    for day_index, day in enumerate(week["contributionDays"]):

        count = day["contributionCount"]

        if count == 0:
            level = 0
        elif count <= 2:
            level = 1
        elif count <= 5:
            level = 2
        elif count <= 9:
            level = 3
        else:
            level = 4

        x = 30 + week_index * 14
        y = 200 + day_index * 10

        svg.append(
            f'<rect x="{x}" y="{y}" '
            f'width="11" height="8" '
            f'fill="{colors[level]}"/>'
        )

svg.append('''
    <text x="400" y="288"
          font-size="11"
          text-anchor="middle"
          fill="#39FF14">
        ACTIVITY LOG ▸ LAST 12 MONTHS
    </text>

    </g>
    </svg>
''')

Path("assets").mkdir(exist_ok=True)

Path("assets/stats.svg").write_text(
    "\n".join(svg),
    encoding="utf-8"
)

print("Player statistics generated successfully!")
