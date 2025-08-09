from PIL import Image, ImageDraw, ImageFont
import os

# Set up image parameters
width = 1200
height = 1000
background_color = (255, 255, 255)  # White background
text_color = (0, 0, 0)  # Black text
box_color = (0, 0, 255, 50)  # Light blue for boxes
arrow_color = (0, 0, 0)  # Black arrows

# Create a new image with white background
img = Image.new('RGB', (width, height), background_color)
draw = ImageDraw.Draw(img)

# Try to load a font, fall back to default if not available
try:
    # Try to use a monospace font for better ASCII art rendering
    font = ImageFont.truetype("consola.ttf", 14)
except IOError:
    # Fall back to default font
    font = ImageFont.load_default()

# Read the ASCII diagram
with open('flowDiageam.txt', 'r', encoding='utf-8') as f:
    diagram_text = f.read()

# Draw the text on the image
draw.text((20, 20), diagram_text, fill=text_color, font=font)

# Add a title
title_font_size = 24
try:
    title_font = ImageFont.truetype("arial.ttf", title_font_size)
except IOError:
    title_font = ImageFont.load_default()

title = "Loan Management API - Architecture Flow Diagram"
title_width = draw.textlength(title, font=title_font)
draw.text(((width - title_width) // 2, 10), title, fill=(0, 0, 128), font=title_font)

# Save the image
img.save('flow_diagram.jpg', 'JPEG', quality=95)

print("Flow diagram image created successfully as 'flow_diagram.jpg'")