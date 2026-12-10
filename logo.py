"""Draws the Clip Vyrex avatar (800x800) and banner (2560x1440)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).parent / "brand"
OUT.mkdir(exist_ok=True)
BOLD = "C:/Windows/Fonts/ariblk.ttf"


def gradient(w, h, a, b):
    mask = Image.linear_gradient("L").rotate(45, expand=True).resize((w * 2, h * 2))
    mask = mask.crop((w // 2, h // 2, w // 2 + w, h // 2 + h))
    return Image.composite(Image.new("RGB", (w, h), b), Image.new("RGB", (w, h), a), mask)


def mark(size):
    """A white V whose right arm is sliced off, with a yellow play triangle: a clip being cut."""
    s = size * 4
    img = gradient(s, s, (124, 58, 237), (24, 10, 60))
    d = ImageDraw.Draw(img)
    p = lambda pts: [(x * s, y * s) for x, y in pts]
    d.polygon(p([(.17, .25), (.35, .25), (.50, .59), (.65, .25), (.83, .25), (.59, .79), (.41, .79)]), fill="white")
    d.line(p([(.56, .47), (.90, .33)]), fill=(56, 22, 130), width=s // 32)
    d.polygon(p([(.44, .20), (.44, .40), (.60, .30)]), fill=(255, 230, 0))
    return img.resize((size, size), Image.LANCZOS)


mark(800).save(OUT / "avatar.png")

banner = gradient(2560, 1440, (88, 28, 200), (16, 8, 40))
d = ImageDraw.Draw(banner)
big, small = ImageFont.truetype(BOLD, 150), ImageFont.truetype(BOLD, 52)
icon = mark(260)
round_mask = Image.new("L", icon.size, 0)
ImageDraw.Draw(round_mask).ellipse((0, 0, 260, 260), fill=255)
text_w = d.textlength("CLIP VYREX", font=big)
x = int((2560 - (260 + 50 + text_w)) / 2)  # stays inside the 1546x423 safe area
banner.paste(icon, (x, 590), round_mask)
d.text((x + 310, 600), "CLIP VYREX", font=big, fill="white")
d.text((x + 316, 780), "STREAM MOMENTS, RANKED DAILY", font=small, fill=(255, 230, 0))
banner.save(OUT / "banner.png")
