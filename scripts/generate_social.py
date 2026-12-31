from pathlib import Path

channels = [
    ("linkedin", "LINKEDIN", "#00D9FF", "in"),
    ("twitter", "X / TWITTER", "#C9D1D9", "X")
]

output = Path("assets/social")
output.mkdir(parents=True, exist_ok=True)

for filename, title, color, logo_text in channels:

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg"
     width="240" height="48"
     viewBox="0 0 240 48">

    <rect x="1" y="1"
          width="238" height="46"
          fill="#14251A"
          stroke="#39FF14"
          stroke-width="2"/>

    <!-- Logo box -->
    <rect x="12" y="12"
          width="24" height="24"
          fill="none"
          stroke="{color}"
          stroke-width="2"/>

    <!-- Logo text -->
    <text x="24" y="29"
          font-family="monospace"
          font-size="14"
          font-weight="bold"
          text-anchor="middle"
          fill="{color}">
        {logo_text}
    </text>

    <!-- Title -->
    <text x="136" y="30"
          font-family="monospace"
          font-size="18"
          font-weight="bold"
          text-anchor="middle"
          fill="{color}">
        {title}
    </text>

</svg>
"""

    (output / f"{filename}.svg").write_text(
        svg.strip(),
        encoding="utf-8"
    )

    print(f"Generated: {filename}.svg")