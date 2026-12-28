
from pathlib import Path
import xml.etree.ElementTree as ET

path = Path("dist/snake.svg")

# Read the original animated SVG
original = path.read_text(encoding="utf-8")

# Retrieve the original viewBox
root = ET.fromstring(original)
viewbox = root.attrib["viewBox"]

# Preserve the original animation and CSS
start = original.index("<svg")
start = original.index(">", start) + 1
end = original.rindex("</svg>")

content = original[start:end]

# Create the arcade-style frame
framed = f"""
<svg xmlns="http://www.w3.org/2000/svg"
     width="800"
     height="250"
     viewBox="0 0 800 250">

    <!-- Background -->
    <rect width="800" height="250"
          fill="#080E0B"/>

    <!-- Outer border -->
    <rect x="12" y="12"
          width="776" height="226"
          fill="none"
          stroke="#26432E"/>

    <!-- Heading -->
    <text x="30" y="40"
          font-family="monospace"
          font-size="18"
          fill="#FFD866">
        02 ▸ CONTRIBUTION GAME
    </text>

    <!-- Original animated contribution snake -->
    <svg x="24" y="48"
         width="752" height="164"
         viewBox="{viewbox}"
         preserveAspectRatio="xMidYMid meet">

        {content}

    </svg>

    <!-- Footer -->
    <text x="400" y="226"
          font-family="monospace"
          font-size="11"
          text-anchor="middle"
          fill="#39FF14">
        COLLECT CONTRIBUTIONS ▸ KEEP BUILDING
    </text>

</svg>
"""

# Save the framed animation
path.write_text(framed.strip(), encoding="utf-8")

print("Contribution game frame added successfully!")
