from PIL import Image, ImageDraw, ImageFont
import os
from math import cos, sin, radians

# Set up image parameters
width = 1200
height = 1500
background_color = (240, 248, 255)  # AliceBlue background

# Component colors - vibrant and distinct
colors = {
    "client": (70, 130, 180),       # Steel Blue
    "fastapi": (65, 105, 225),      # Royal Blue
    "routers": (106, 90, 205),      # Slate Blue
    "schemas": (138, 43, 226),      # Blue Violet
    "models": (148, 0, 211),        # Dark Violet
    "database": (75, 0, 130),       # Indigo
    "text": (20, 20, 20),           # Near Black
    "arrows": (30, 30, 30),         # Dark Gray
    "title": (0, 0, 128)            # Navy Blue
}

# Create a new image with background
img = Image.new('RGB', (width, height), background_color)
draw = ImageDraw.Draw(img)

# Try to load fonts
try:
    title_font = ImageFont.truetype("arial.ttf", 36)
    header_font = ImageFont.truetype("arial.ttf", 24)
    component_font = ImageFont.truetype("arial.ttf", 18)
    label_font = ImageFont.truetype("arial.ttf", 16)
except IOError:
    # Fall back to default font
    title_font = ImageFont.load_default()
    header_font = ImageFont.load_default()
    component_font = ImageFont.load_default()
    label_font = ImageFont.load_default()

# Helper function to draw a rounded rectangle
def draw_rounded_rectangle(draw, xy, radius, fill):
    x1, y1, x2, y2 = xy
    draw.rectangle((x1 + radius, y1, x2 - radius, y2), fill=fill)
    draw.rectangle((x1, y1 + radius, x2, y2 - radius), fill=fill)
    
    # Draw the four corner circles
    draw.ellipse((x1, y1, x1 + 2 * radius, y1 + 2 * radius), fill=fill)
    draw.ellipse((x2 - 2 * radius, y1, x2, y1 + 2 * radius), fill=fill)
    draw.ellipse((x1, y2 - 2 * radius, x2, y2), fill=fill)
    draw.ellipse((x2 - 2 * radius, y2 - 2 * radius, x2, y2), fill=fill)

# Helper function to draw an arrow
def draw_arrow(draw, start, end, color, width=3, head_length=20):
    draw.line([start, end], fill=color, width=width)
    
    # Calculate the angle of the line
    angle = -radians(90)  # Default to pointing down
    if end[0] != start[0]:  # Avoid division by zero
        angle = -radians(0)  # Horizontal arrow
    
    # Draw the arrowhead
    x, y = end
    dx1 = x - head_length * cos(angle - radians(30))
    dy1 = y - head_length * sin(angle - radians(30))
    dx2 = x - head_length * cos(angle + radians(30))
    dy2 = y - head_length * sin(angle + radians(30))
    
    draw.polygon([(x, y), (dx1, dy1), (dx2, dy2)], fill=color)

# Draw title
title = "Loan Management API - Architecture Diagram"
title_width = draw.textlength(title, font=title_font)
draw.text(((width - title_width) // 2, 30), title, fill=colors["title"], font=title_font)

# Define component positions and sizes
margin = 50
component_width = 900
component_height = 150
component_spacing = 70
radius = 20

# Starting Y position after the title
y_pos = 120

# Draw Client Applications component
client_y = y_pos
draw_rounded_rectangle(draw, (margin, client_y, margin + component_width, client_y + component_height), 
                      radius, colors["client"])

# Draw client icon (simplified browser symbol)
browser_x = margin + 50
browser_y = client_y + 40
browser_width = 70
browser_height = 70
draw.rectangle((browser_x, browser_y, browser_x + browser_width, browser_y + browser_height), 
              fill=(255, 255, 255), outline=colors["text"], width=2)
draw.rectangle((browser_x, browser_y, browser_x + browser_width, browser_y + 15), 
              fill=colors["client"], outline=colors["text"], width=2)
draw.line([(browser_x + 15, browser_y + 7), (browser_x + 55, browser_y + 7)], 
         fill=(255, 255, 255), width=2)

# Add client component text
client_text = "Client Applications"
draw.text((margin + 150, client_y + 60), client_text, fill=(255, 255, 255), font=header_font)
draw.text((margin + 150, client_y + 100), "Web Browsers, Mobile Apps, Other Services", 
         fill=(255, 255, 255), font=component_font)

# Draw arrow from client to FastAPI
arrow_start = (margin + component_width // 2, client_y + component_height)
arrow_end = (margin + component_width // 2, client_y + component_height + component_spacing)
draw_arrow(draw, arrow_start, arrow_end, colors["arrows"])

# Draw FastAPI App component
fastapi_y = client_y + component_height + component_spacing
draw_rounded_rectangle(draw, (margin, fastapi_y, margin + component_width, fastapi_y + component_height), 
                      radius, colors["fastapi"])

# Draw FastAPI icon (simplified API symbol)
api_x = margin + 50
api_y = fastapi_y + 40
api_width = 70
api_height = 70
draw.rectangle((api_x, api_y, api_x + api_width, api_y + api_height), 
              fill=(255, 255, 255), outline=colors["text"], width=2)
draw.text((api_x + 10, api_y + 15), "API", fill=colors["fastapi"], font=header_font)
draw.text((api_x + 15, api_y + 45), "Fast", fill=colors["fastapi"], font=component_font)

# Add FastAPI component text
fastapi_text = "FastAPI App"
draw.text((margin + 150, fastapi_y + 40), fastapi_text, fill=(255, 255, 255), font=header_font)
draw.text((margin + 150, fastapi_y + 80), "CORS Middleware, Exception Handlers", 
         fill=(255, 255, 255), font=component_font)

# Draw arrow from FastAPI to Routers
arrow_start = (margin + component_width // 2, fastapi_y + component_height)
arrow_end = (margin + component_width // 2, fastapi_y + component_height + component_spacing)
draw_arrow(draw, arrow_start, arrow_end, colors["arrows"])

# Draw API Routers component
routers_y = fastapi_y + component_height + component_spacing
draw_rounded_rectangle(draw, (margin, routers_y, margin + component_width, routers_y + component_height + 50), 
                      radius, colors["routers"])

# Draw router icon (simplified routing symbol)
router_x = margin + 50
router_y = routers_y + 40
router_width = 70
router_height = 70
draw.rectangle((router_x, router_y, router_x + router_width, router_y + router_height), 
              fill=(255, 255, 255), outline=colors["text"], width=2)
# Draw routing lines inside the icon
draw.line([(router_x + 10, router_y + 35), (router_x + 60, router_y + 35)], 
         fill=colors["routers"], width=3)
draw.line([(router_x + 35, router_y + 10), (router_x + 35, router_y + 60)], 
         fill=colors["routers"], width=3)
draw.line([(router_x + 10, router_y + 10), (router_x + 60, router_y + 60)], 
         fill=colors["routers"], width=3)
draw.line([(router_x + 60, router_y + 10), (router_x + 10, router_y + 60)], 
         fill=colors["routers"], width=3)

# Add Routers component text
routers_text = "API Routers"
draw.text((margin + 150, routers_y + 40), routers_text, fill=(255, 255, 255), font=header_font)
draw.text((margin + 150, routers_y + 80), "Loans Router: Create, Read, Update, Delete, List", 
         fill=(255, 255, 255), font=component_font)

# Draw CRUD operations
crud_y = routers_y + 120
crud_width = 120
crud_height = 40
crud_spacing = 20
crud_x_start = margin + 150

# Create
crud_create_x = crud_x_start
draw_rounded_rectangle(draw, (crud_create_x, crud_y, crud_create_x + crud_width, crud_y + crud_height), 
                      10, (255, 255, 255))
draw.text((crud_create_x + 30, crud_y + 10), "Create", fill=colors["routers"], font=component_font)

# Read
crud_read_x = crud_create_x + crud_width + crud_spacing
draw_rounded_rectangle(draw, (crud_read_x, crud_y, crud_read_x + crud_width, crud_y + crud_height), 
                      10, (255, 255, 255))
draw.text((crud_read_x + 35, crud_y + 10), "Read", fill=colors["routers"], font=component_font)

# Update
crud_update_x = crud_read_x + crud_width + crud_spacing
draw_rounded_rectangle(draw, (crud_update_x, crud_y, crud_update_x + crud_width, crud_y + crud_height), 
                      10, (255, 255, 255))
draw.text((crud_update_x + 30, crud_y + 10), "Update", fill=colors["routers"], font=component_font)

# Delete
crud_delete_x = crud_update_x + crud_width + crud_spacing
draw_rounded_rectangle(draw, (crud_delete_x, crud_y, crud_delete_x + crud_width, crud_y + crud_height), 
                      10, (255, 255, 255))
draw.text((crud_delete_x + 30, crud_y + 10), "Delete", fill=colors["routers"], font=component_font)

# Draw arrow from Routers to Schemas
arrow_start = (margin + component_width // 2, routers_y + component_height + 50)
arrow_end = (margin + component_width // 2, routers_y + component_height + 50 + component_spacing)
draw_arrow(draw, arrow_start, arrow_end, colors["arrows"])

# Draw Pydantic Schemas component
schemas_y = routers_y + component_height + 50 + component_spacing
draw_rounded_rectangle(draw, (margin, schemas_y, margin + component_width, schemas_y + component_height), 
                      radius, colors["schemas"])

# Draw schema icon (simplified document symbol)
schema_x = margin + 50
schema_y = schemas_y + 40
schema_width = 70
schema_height = 70
draw.rectangle((schema_x, schema_y, schema_x + schema_width, schema_y + schema_height), 
              fill=(255, 255, 255), outline=colors["text"], width=2)
# Draw lines representing text in a document
for i in range(5):
    y_offset = schema_y + 15 + i * 10
    line_width = schema_width - 20 - (i % 2) * 15  # Alternate line lengths
    draw.line([(schema_x + 10, y_offset), (schema_x + 10 + line_width, y_offset)], 
             fill=colors["schemas"], width=2)

# Add Schemas component text
schemas_text = "Pydantic Schemas"
draw.text((margin + 150, schemas_y + 40), schemas_text, fill=(255, 255, 255), font=header_font)
draw.text((margin + 150, schemas_y + 80), "LoanBase, LoanCreate, LoanUpdate, LoanInDB, Loan, PaginatedLoans", 
         fill=(255, 255, 255), font=component_font)

# Draw arrow from Schemas to Models
arrow_start = (margin + component_width // 2, schemas_y + component_height)
arrow_end = (margin + component_width // 2, schemas_y + component_height + component_spacing)
draw_arrow(draw, arrow_start, arrow_end, colors["arrows"])

# Draw SQLAlchemy Models component
models_y = schemas_y + component_height + component_spacing
draw_rounded_rectangle(draw, (margin, models_y, margin + component_width, models_y + component_height), 
                      radius, colors["models"])

# Draw model icon (simplified database table symbol)
model_x = margin + 50
model_y = models_y + 40
model_width = 70
model_height = 70
draw.rectangle((model_x, model_y, model_x + model_width, model_y + model_height), 
              fill=(255, 255, 255), outline=colors["text"], width=2)
# Draw header row
draw.rectangle((model_x, model_y, model_x + model_width, model_y + 15), 
              fill=colors["models"], outline=colors["text"], width=2)
# Draw row lines
for i in range(1, 4):
    y_offset = model_y + 15 + i * 15
    draw.line([(model_x, y_offset), (model_x + model_width, y_offset)], 
             fill=colors["text"], width=1)

# Add Models component text
models_text = "SQLAlchemy Models"
draw.text((margin + 150, models_y + 40), models_text, fill=(255, 255, 255), font=header_font)
draw.text((margin + 150, models_y + 80), "Loan Model: customer_name, loan_amount, interest_rate, etc.", 
         fill=(255, 255, 255), font=component_font)

# Draw arrow from Models to Database
arrow_start = (margin + component_width // 2, models_y + component_height)
arrow_end = (margin + component_width // 2, models_y + component_height + component_spacing)
draw_arrow(draw, arrow_start, arrow_end, colors["arrows"])

# Draw Database Connection component
database_y = models_y + component_height + component_spacing
draw_rounded_rectangle(draw, (margin, database_y, margin + component_width, database_y + component_height), 
                      radius, colors["database"])

# Draw database icon (simplified cylinder symbol)
db_x = margin + 50
db_y = database_y + 40
db_width = 70
db_height = 70
# Draw cylinder top ellipse
draw.ellipse((db_x, db_y, db_x + db_width, db_y + 20), 
            fill=(255, 255, 255), outline=colors["text"], width=2)
# Draw cylinder body
draw.rectangle((db_x, db_y + 10, db_x + db_width, db_y + db_height - 10), 
              fill=(255, 255, 255), outline=colors["text"], width=2)
# Draw cylinder bottom ellipse
draw.ellipse((db_x, db_y + db_height - 20, db_x + db_width, db_y + db_height), 
            fill=(255, 255, 255), outline=colors["text"], width=2)

# Add Database component text
database_text = "Database Connection"
draw.text((margin + 150, database_y + 40), database_text, fill=(255, 255, 255), font=header_font)
draw.text((margin + 150, database_y + 80), "SQLite In-Memory Database", 
         fill=(255, 255, 255), font=component_font)

# Add a legend for the data flow
legend_y = database_y + component_height + 50
draw.text((margin, legend_y), "Data Flow:", fill=colors["text"], font=header_font)
draw_arrow(draw, (margin + 150, legend_y + 15), (margin + 250, legend_y + 15), colors["arrows"])
draw.text((margin + 270, legend_y), "Request/Response Path", fill=colors["text"], font=component_font)

# Add a note about the architecture
note_y = legend_y + 50
note_text = [
    "This architecture follows a layered approach where:",
    "• Client applications send HTTP requests to the FastAPI application",
    "• FastAPI routes the requests to the appropriate endpoint handlers",
    "• Pydantic schemas validate the incoming and outgoing data",
    "• SQLAlchemy models define the database structure",
    "• The in-memory SQLite database stores the data temporarily"
]
for i, line in enumerate(note_text):
    draw.text((margin, note_y + i * 30), line, fill=colors["text"], font=component_font)

# Save the image
img.save('colorful_architecture_diagram.jpg', 'JPEG', quality=95)

print("Colorful architecture diagram created successfully as 'colorful_architecture_diagram.jpg'")