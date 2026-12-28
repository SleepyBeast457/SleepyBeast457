from pathlib import Path

channels = [
    ("linkedin", "LINKEDIN", "Professional Network", "#00D9FF"),
    ("twitter", "X / TWITTER", "Tech &amp; Community", "#C9D1D9"),
    ("email", "EMAIL", "Direct Communication", "#39FF14"),
]

output = Path("assets/social")
output.mkdir(parents=True, exist_ok=True)

for filename, title, subtitle, color in channels:
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg"
     width="368" height="78"
     viewBox="1 1 368 78">

    <rect width="370" height="80" fill="#080E0B"/>

    <rect x="2" y="2"
        width="366" height="76"
        fill="#14251A"
        stroke="#39FF14"
        stroke-width="2"/>

    <text x="18" y="31"
          font-family="monospace"
          font-size="17"
          font-weight="bold"
          fill="{color}">
        ▸ {title}
    </text>

    <text x="18" y="55"
          font-family="monospace"
          font-size="12"
          fill="#C9D1D9">
        {subtitle}
    </text>

    <rect x="345" y="15"
          width="8" height="8"
          fill="{color}"/>
</svg>
"""
    (output / f"{filename}.svg").write_text(svg.strip(), encoding="utf-8")
    print(f"Generated: {filename}.svg")