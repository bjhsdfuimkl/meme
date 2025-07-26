import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import os

st.set_page_config(page_title="Meme Generator", layout="centered")

TEMPLATE_DIR = "templates"
FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def generate_meme(image_path, top_text, bottom_text):
    image = Image.open(image_path)
    draw = ImageDraw.Draw(image)
    image_width, image_height = image.size

    font_size = int(image_height/12)
    font = ImageFont.truetype(FONT_PATH, font_size)

    top_w, top_h = draw.textsize(top_text, font=font)
    draw.text(((image_width - top_w) / 2, 10), top_text, font=font, fill="white", stroke_width=2, stroke_fill="black")

    bottom_w, bottom_h = draw.textsize(bottom_text, font=font)
    draw.text(((image_width - bottom_w) / 2, image_height - bottom_h - 10), bottom_text, font=font, fill="white", stroke_width=2, stroke_fill="black")

    return image

st.title("🔥 Meme Generator")

templates = os.listdir(TEMPLATE_DIR)
selected_template = st.selectbox("Choose a meme template", templates)
top_text = st.text_input("Top Text", "WHEN AI STARTS CODING...")
bottom_text = st.text_input("Bottom Text", "DEVS PANIC 😱")

if st.button("Generate"):
    image_path = os.path.join(TEMPLATE_DIR, selected_template)
    meme = generate_meme(image_path, top_text.upper(), bottom_text.upper())
    st.image(meme, use_column_width=True)

    meme.save("generated_meme.jpg")
    with open("generated_meme.jpg", "rb") as file:
        btn = st.download_button(
            label="Download Meme",
            data=file,
            file_name="meme.jpg",
            mime="image/jpeg"
        )
