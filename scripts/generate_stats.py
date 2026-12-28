
import json
import os
import urllib.request
from pathlib import Path

USERNAME = "SleepyBeast457"
TOKEN = os.environ["GH_TOKEN"]

# GitHub GraphQL query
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
      }
    }
  }
}
"""

# Send API request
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

# Extract statistics
user = result["data"]["user"]
activity = user["contributionsCollection"]
calendar = activity["contributionCalendar"]

stats = [
    ("COMMITS", activity["totalCommitContributions"]),
    ("PUBLIC REPOS", user["repositories"]["totalCount"]),
    ("PULL REQUESTS", activity["totalPullRequestContributions"]),
    ("CONTRIBUTIONS", calendar["totalContributions"])
]

# Initialize SVG
svg = [
    '<svg xmlns="http://www.w3.org/2000/svg" '
    'width="800" height="210" viewBox="0 0 800 210">',

    '<rect width="800" height="210" fill="#080E0B"/>',

    '<rect x="12" y="12" width="776" height="186" '
    'fill="none" stroke="#26432E"/>',

    '<g font-family="monospace">',

    '<text x="30" y="40" fill="#FFD866" font-size="18">'
    '01 ▸ PERFORMANCE RECORD</text>'
]

# Generate statistics cards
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

# Footer
svg.append('''
    <text x="400" y="180"
          font-size="11"
          text-anchor="middle"
          fill="#39FF14">
        ACTIVITY: LAST 12 MONTHS | REPOS: CURRENT
    </text>

    </g>
    </svg>
''')

# Save generated SVG
Path("assets").mkdir(exist_ok=True)

Path("assets/stats.svg").write_text(
    "\\n".join(svg),
    encoding="utf-8"
)

print("Player statistics generated successfully!")
