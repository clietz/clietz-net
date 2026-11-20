"""Generate a 1024x1024 PNG icon for Clietz Inc. Plaid application."""
from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
img = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
draw = ImageDraw.Draw(img)

dark_blue = (30, 64, 175)
mid_blue = (26, 86, 219)
light_blue = (147, 197, 253)
white = (255, 255, 255)

# Background: rounded square
radius = 180
draw.rounded_rectangle([0, 0, SIZE - 1, SIZE - 1], radius=radius, fill=dark_blue)

# -- House icon (centered) --
cx = SIZE // 2
cy = SIZE // 2 - 50  # shift up to leave room for text

# Roof (triangle) - draw first, in mid-blue so it's visible against dark bg
roof_peak = (cx, cy - 200)
roof_left = (cx - 260, cy + 10)
roof_right = (cx + 260, cy + 10)
draw.polygon([roof_peak, roof_left, roof_right], fill=mid_blue)
# Roof outline for definition
draw.line([roof_peak, roof_left], fill=light_blue, width=5)
draw.line([roof_peak, roof_right], fill=light_blue, width=5)

# House body
body_left = cx - 190
body_right = cx + 190
body_top = cy - 10
body_bottom = cy + 240
draw.rounded_rectangle(
    [body_left, body_top, body_right, body_bottom],
    radius=12,
    fill=mid_blue
)

# Door
door_w, door_h = 80, 140
door_left = cx - door_w // 2
door_top = body_bottom - door_h
draw.rounded_rectangle(
    [door_left, door_top, door_left + door_w, body_bottom],
    radius=8,
    fill=white
)
# Door knob
draw.ellipse(
    [door_left + door_w - 26, door_top + door_h // 2 - 5,
     door_left + door_w - 14, door_top + door_h // 2 + 7],
    fill=dark_blue
)

# Windows (2x2 grid)
win_size = 60
for wx, wy in [
    (cx - 145, body_top + 30),
    (cx - 145, body_top + 110),
    (cx + 85, body_top + 30),
    (cx + 85, body_top + 110),
]:
    draw.rounded_rectangle(
        [wx, wy, wx + win_size, wy + win_size],
        radius=6,
        fill=light_blue
    )
    # Window cross
    mx = wx + win_size // 2
    my = wy + win_size // 2
    draw.line([(mx, wy + 4), (mx, wy + win_size - 4)], fill=mid_blue, width=3)
    draw.line([(wx + 4, my), (wx + win_size - 4, my)], fill=mid_blue, width=3)

# -- Signal waves (top right of house, emanating from roof) --
wave_cx = cx + 210
wave_cy = cy - 120
for i, r in enumerate([50, 85, 120]):
    alpha = 255 - i * 55
    draw.arc(
        [wave_cx - r, wave_cy - r, wave_cx + r, wave_cy + r],
        start=-65, end=25,
        fill=(*light_blue, alpha),
        width=6
    )

# Small wifi dot at wave origin
draw.ellipse([wave_cx - 8, wave_cy - 8, wave_cx + 8, wave_cy + 8], fill=light_blue)

# -- Text --
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 90)
    font_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 46)
except OSError:
    font = ImageFont.load_default()
    font_small = font

text_y = body_bottom + 40

# "CLIETZ"
text = "CLIETZ"
bbox_text = draw.textbbox((0, 0), text, font=font)
tw = bbox_text[2] - bbox_text[0]
draw.text((cx - tw // 2, text_y), text, fill=white, font=font)

# "INC."
sub_text = "INC."
bbox_sub = draw.textbbox((0, 0), sub_text, font=font_small)
sw = bbox_sub[2] - bbox_sub[0]
draw.text((cx - sw // 2, text_y + 95), sub_text, fill=(*white, 180), font=font_small)

# Save
output_path = "/home/cml/code/projects/clietz-net/icon.png"
img.save(output_path, "PNG", optimize=True)

import os
size_bytes = os.path.getsize(output_path)
print(f"Saved: {output_path}")
print(f"Size: {size_bytes:,} bytes ({size_bytes / 1024 / 1024:.2f} MB)")
print(f"Dimensions: {img.size}")
