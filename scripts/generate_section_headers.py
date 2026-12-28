from pathlib import Path
from xml.sax.saxutils import escape

sections = [
    ("player-profile", "01", "PLAYER PROFILE"),
    ("skill-inventory", "02", "SKILL INVENTORY"),
    ("active-quests", "03", "ACTIVE QUESTS"),
    ("completed-missions", "04", "COMPLETED MISSIONS"),
    ("achievements", "05", "ACHIEVEMENTS UNLOCKED"),
    ("player-statistics", "06", "PLAYER STATISTICS"),
]

output = Path("assets/sections")
output.mkdir(parents=True, exist_ok=True)

for filename, number, title in sections:

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg"
     width="800" height="44"
     viewBox="0 0 800 44">

    <title>{escape(title)}</title>

    <!-- Background -->
    <rect width="800" height="44"
          fill="#080E0B"/>

    <!-- Neon border -->
    <rect x="1" y="1"
          width="798" height="42"
          fill="none"
          stroke="#39FF14"
          stroke-width="2"/>

    <!-- Section title -->
    <text x="18" y="28"
          font-family="monospace"
          font-size="18"
          font-weight="bold"
          fill="#FFD866">
        {number} ▸ {escape(title)}
    </text>

    <!-- Decorative pixel elements -->
    <g fill="#39FF14">
        <rect x="754" y="17" width="6" height="6"/>
        <rect x="765" y="17" width="6" height="6"/>
        <rect x="776" y="17" width="6" height="6"/>
    </g>

</svg>
"""

    (output / f"{filename}.svg").write_text(
        svg.strip(),
        encoding="utf-8"
    )

    print(f"Generated: {filename}.svg")
