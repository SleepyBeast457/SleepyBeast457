
from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET
import textwrap
import base64
import subprocess
import tempfile

# ==========================
# SHARED NEON THEME
# ==========================

GREEN = "#39FF14"
CYAN = "#00D9FF"
GOLD = "#FFD866"
WHITE = "#F0F6FC"
BG = "#080E0B"
CARD = "#14251A"

WIDTH = 800

OUTPUT = Path("assets/panels")
OUTPUT.mkdir(parents=True, exist_ok=True)


# ==========================
# REUSABLE SVG COMPONENTS
# ==========================

def rect(x, y, w, h, fill=CARD, stroke=GREEN):
    return f'''
    <rect x="{x}" y="{y}"
          width="{w}" height="{h}"
          fill="{fill}" stroke="{stroke}"/>
    '''


def text(x, y, value, color=WHITE, size=22,
         weight="normal", anchor="start"):

    return f'''
    <text x="{x}" y="{y}"
          font-family="monospace"
          font-size="{size}"
          font-weight="{weight}"
          text-anchor="{anchor}"
          fill="{color}">{escape(value)}</text>
    '''


def save_panel(filename, height, content):

    svg = f'''
<svg xmlns="http://www.w3.org/2000/svg"
     xmlns:xlink="http://www.w3.org/1999/xlink"
     width="{WIDTH}" height="{height}"
     viewBox="0 0 {WIDTH} {height}">

    <rect width="{WIDTH}" height="{height}" fill="{BG}"/>

    <rect x="1" y="1"
          width="{WIDTH - 2}" height="{height - 2}"
          fill="none" stroke="{GREEN}"
          stroke-width="2"/>

    {content}

</svg>
'''

    # Validate before saving
    ET.fromstring(svg)

    (OUTPUT / f"{filename}.svg").write_text(
        svg.strip(), encoding="utf-8"
    )

    print(f"Generated: {filename}.svg")


def information_panel(filename, rows):

    content = ""
    y = 38

    for value, color, size in rows:

        if not value:
            y += 12
            continue

        max_chars = int(748 / (size * 0.62))

        for line in textwrap.wrap(value, width=max_chars):
            content += text(26, y, line, color, size)
            y += size + 10

    save_panel(filename, y + 10, content)


# ==========================
# 01. PLAYER PROFILE
# ==========================

# Create a small avatar for embedding.
# The original avatar remains unchanged.

with tempfile.TemporaryDirectory() as directory:

    thumbnail = Path(directory) / "avatar.webp"

    subprocess.run([
        "ffmpeg", "-loglevel", "error",
        "-i", "assets/player-avatar.webp",
        "-vf", "scale=320:320:force_original_aspect_ratio=decrease:flags=neighbor",
        "-frames:v", "1",
        "-c:v", "libwebp",
        "-quality", "85",
        str(thumbnail)
    ], check=True)

    avatar = base64.b64encode(
        thumbnail.read_bytes()
    ).decode("ascii")

content = rect(24, 24, 220, 220)

content += f'''
<image x="29" y="29"
       width="210" height="210"
       href="data:image/webp;base64,{avatar}"/>
'''

content += text(134, 277, "PLAYER 01",
                GOLD, 22, "bold", "middle")

content += text(134, 309, "SYSTEM ONLINE",
                GREEN, 18, "normal", "middle")

fields = [
    ("NAME", "Kishor Kumar Baruah"),
    ("CLASS", "Software Developer"),
    ("EDUCATION", "B.Tech CSE"),
    ("SPECIALIZATION", "AI/ML, Computer Vision, AI Agents"),
    ("EXPERIENCE", "Ex SDE Intern @ ADP"),
    ("GUILD", "GDGoC Organizer - ADBU"),
    ("CURRENT QUEST", "3D Gaussian Splatting")
]

for i, (label, value) in enumerate(fields):

    y = 32 + i * 48

    content += text(270, y, label, CYAN, 15, "bold")
    content += text(270, y + 23, value, WHITE, 21)

content += text(
    400, 382,
    "ALWAYS LEARNING ▸ ALWAYS BUILDING",
    GREEN, 16, "normal", "middle"
)

save_panel("profile", 402, content)


# ==========================
# 02. SKILL INVENTORY
# ==========================

categories = [
    ("01 ▸ PROGRAMMING & DATABASES", GREEN,
     ["python", "java", "c", "sql", "mongodb"]),

    ("02 ▸ AI & MACHINE LEARNING", CYAN,
     ["pytorch", "scikit-learn", "numpy", "pandas"]),

    ("03 ▸ DEVELOPMENT ENVIRONMENT", GOLD,
     ["git", "github", "linux", "vs-code", "anaconda"])
]

content = ""

for i, (label, color, badges) in enumerate(categories):

    y = 18 + i * 108

    content += rect(18, y, 764, 96, CARD, "#34533D")
    content += text(32, y + 28, label, color, 19, "bold")

    x = 32
    scale = 1.3

    for badge in badges:

        original = Path(
            f"assets/skills/{badge}.svg"
        ).read_text(encoding="utf-8")

        root = ET.fromstring(original)

        w = float(root.attrib["width"])
        h = float(root.attrib["height"])

        start = original.index(
            ">", original.index("<svg")
        ) + 1

        end = original.rindex("</svg>")

        inner = original[start:end]

        content += f'''
        <svg x="{x}" y="{y + 44}"
             width="{w * scale}" height="{h * scale}"
             viewBox="0 0 {w} {h}">
            {inner}
        </svg>
        '''

        x += w * scale + 9

content += text(
    400, 365,
    "14 SKILLS EQUIPPED ▸ CONSTANTLY UPGRADING",
    GREEN, 16, "normal", "middle"
)

save_panel("inventory", 385, content)


# ==========================
# 03. ACTIVE QUESTS
# ==========================

information_panel("active-quest", [
    ("QUEST 001 ▸ MAIN STORYLINE", GOLD, 18),
    ("3D Gaussian Splatting", GREEN, 28),
    ("", WHITE, 20),
    ("OBJECTIVE", CYAN, 18),
    ("Exploring photorealistic 3D scene reconstruction "
     "for the digital preservation of Assam's "
     "cultural heritage.", WHITE, 22),
    ("", WHITE, 20),
    ("EQUIPPED TECHNOLOGIES", CYAN, 18),
    ("Computer Vision | PyTorch | 3D Reconstruction", CYAN, 19),
    ("", WHITE, 20),
    ("● RESEARCH IN PROGRESS", GREEN, 20)
])


# ==========================
# 04. COMPLETED MISSIONS
# ==========================

information_panel("mission-yak", [
    ("MISSION 001 ▸ RESEARCH", GOLD, 18),
    ("Yak Re-ID", GREEN, 28),
    ("JUN 2025 - JUL 2025", GOLD, 17),
    ("", WHITE, 20),
    ("Developed a computer vision framework for "
     "detecting, re-identifying and tracking individual "
     "yaks without traditional RFID tags.", WHITE, 22),
    ("", WHITE, 20),
    ("YOLOv11 | MobileNetV2 | DeepSORT", CYAN, 19),
    ("Computer Vision | Deep Learning", CYAN, 19),
    ("", WHITE, 20),
    ("● RESEARCH PUBLISHED", GREEN, 20),
    ("SN Computer Science", GOLD, 19)
])

information_panel("mission-car-damage", [
    ("MISSION 002 ▸ COMPUTER VISION", GOLD, 18),
    ("Car Damage Detector", GREEN, 28),
    ("AUG 2025 - DEC 2025", GOLD, 17),
    ("", WHITE, 20),
    ("Developed a computer vision-based instance "
     "segmentation model for detecting and "
     "classifying vehicle damage.", WHITE, 22),
    ("", WHITE, 20),
    ("YOLOv8-seg | Instance Segmentation", CYAN, 19),
    ("Computer Vision | Deep Learning", CYAN, 19),
    ("", WHITE, 20),
    ("✓ MISSION COMPLETE", GREEN, 20)
])

information_panel("mission-car-dooring", [
    ("MISSION 003 ▸ AUTOMOTIVE SAFETY", GOLD, 18),
    ("Car Smart Dooring System", GREEN, 28),
    ("NOV 2025", GOLD, 17),
    ("", WHITE, 20),
    ("Developed a vehicle safety system that detects "
     "approaching vehicles and automatically locks "
     "the car door to prevent dooring collisions.",
     WHITE, 22),
    ("", WHITE, 20),
    ("YOLOv8 | IoT | Object Detection", CYAN, 19),
    ("Computer Vision", CYAN, 19),
    ("", WHITE, 20),
    ("✓ MISSION COMPLETE", GREEN, 20)
])


# ==========================
# 05. ACHIEVEMENTS
# ==========================

achievements = [
    ("INDUSTRY INTERN",
     "SDE Intern - ADP, 2026"),

    ("RESEARCH INTERN",
     "Research Intern - ICAR-NRCY, 2025"),

    ("PUBLISHED RESEARCHER",
     "Co-author - SN Computer Science"),

    ("HACKATHON CHAMPION",
     "First Position - Make-A-Thon 2025"),

    ("TOP 10 CONTENDER",
     "TechStorm Innovation Challenge, 2026"),

    ("COMMUNITY LEAD",
     "GDGoC Organizer - ADBU")
]

content = ""

for i, (title, description) in enumerate(achievements):

    y = 18 + i * 86

    content += rect(18, y, 764, 74, CARD, GOLD)
    content += text(35, y + 29, title, GOLD, 21, "bold")
    content += text(35, y + 56, description, WHITE, 19)
    content += text(750, y + 29, "✓", GREEN, 22,
                    "bold", "end")

content += text(
    400, 558,
    "06 ACHIEVEMENTS UNLOCKED ▸ MORE TO COME",
    GREEN, 16, "normal", "middle"
)

save_panel("achievements", 580, content)

print("All neon content panels generated successfully!")
