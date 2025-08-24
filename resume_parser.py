# Install dependencies
!apt-get install -q poppler-utils
!pip install -q pytesseract pdf2image pillow

import pytesseract
from pdf2image import convert_from_path
from google.colab import files
import re

# Step 1: Upload PDF
uploaded = files.upload()
pdf_path = list(uploaded.keys())[0]

# Step 2: Convert PDF pages to images
pages = convert_from_path(pdf_path, dpi=300)

# Step 3: Extract text from each page
text = ""
for page in pages:
    text += pytesseract.image_to_string(page)

# ------------------------------
# Extract Important Information
# ------------------------------

# Extract Email
email = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)

# ✅ Improved Phone Number Regex
# Matches only:
# - Indian numbers like 9876543210
# - Numbers with +91 or +<country>
# - Avoids years like 2018-2019
phone = re.findall(r"(?:\+?\d{1,3}[- ]?)?\d{10}\b", text)

# Extract Name (naive: first non-empty line)
lines = [line.strip() for line in text.split("\n") if line.strip()]
name = lines[0] if lines else "Not Found"

# Extract Skills (search for common keywords)
skills_keywords = ["Python", "Java", "C++", "SQL", "Machine Learning",
                   "Deep Learning", "AI", "Data Science", "NLP", 
                   "TensorFlow", "Keras", "Django", "Flask"]

skills_found = [skill for skill in skills_keywords if skill.lower() in text.lower()]

# ------------------------------
# Show Results
# ------------------------------
print("📄 Extracted Information:")
print(f"Name: {name}")
print(f"Email(s): {email if email else 'Not Found'}")
print(f"Phone(s): {phone if phone else 'Not Found'}")
print(f"Skills: {skills_found if skills_found else 'Not Found'}")
