from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlencode, quote
import xml.etree.ElementTree as ET

output = Path("assets/skills")
output.mkdir(parents=True, exist_ok=True)

skills = [
    # Programming & Query Languages
    ("python", "Python", "python", "#39FF14"),
    ("java", "Java", "openjdk", "#39FF14"),
    ("c", "C", "c", "#39FF14"),
    ("sql", "SQL", None, "#39FF14"),
    ("mongodb", "MongoDB", "mongodb", "#39FF14"),

    # AI & Machine Learning
    ("pytorch", "PyTorch", "pytorch", "#00D9FF"),
    ("scikit-learn", "Scikit-learn", "scikitlearn", "#00D9FF"),
    ("numpy", "NumPy", "numpy", "#00D9FF"),
    ("pandas", "Pandas", "pandas", "#00D9FF"),

    # Development Environment
    ("git", "Git", "git", "#FFD866"),
    ("github", "GitHub", "github", "#FFD866"),
    ("linux", "Linux", "linux", "#FFD866"),
    ("vs-code", "VS Code", "visualstudiocode", "#FFD866"),
    ("anaconda", "Anaconda", "anaconda", "#FFD866"),

    # Documentation & Research
    ("latex", "LaTeX", "latex", "#39FF14"),
]

for filename, label, logo, logo_color in skills:
    params = {
        "style": "for-the-badge",
        "labelColor": "14251A",
        "color": "14251A",
        "logoColor": logo_color.lstrip("#")
    }

    if logo:
        params["logo"] = logo

    encoded_label = quote(label.replace("-", "--"), safe="")

    url = (
        f"https://img.shields.io/badge/"
        f"{encoded_label}-14251A?"
        f"{urlencode(params)}"
    )

    request = Request(
        url,
        headers={"User-Agent": "Retro-GitHub-Profile"}
    )

    with urlopen(request, timeout=30) as response:
        svg = response.read().decode("utf-8")

    root = ET.fromstring(svg)
    width = float(root.attrib["width"])
    height = float(root.attrib["height"])

    border = f"""
    <rect x="0.75" y="0.75"
          width="{width - 1.5}"
          height="{height - 1.5}"
          fill="none"
          stroke="#39FF14"
          stroke-width="1.5"/>
    """

    svg = svg.replace("</svg>", border + "</svg>")
    ET.fromstring(svg)

    (output / f"{filename}.svg").write_text(svg, encoding="utf-8")
    print(f"Generated: {filename}.svg")

print("Skill inventory generated successfully!")