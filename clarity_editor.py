
import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import io
import zipfile

st.set_page_config(page_title="Clarity Editor Lite", layout="centered")
st.title("📱 Clarity Editor (Lite Version)")

st.markdown("""
This mobile-friendly app lets you:
- Upload your avatar or cover image
- Add clarity quotes or subtitles
- Export preview images and clarity kits (.zip)
""")

# Upload section
avatar = st.file_uploader("Upload avatar or thumbnail image (jpg/png)", type=["jpg", "png"])
subtitle = st.text_area("Enter your clarity quote or subtitle")

# Preview and export options
if avatar and subtitle:
    image = Image.open(avatar).convert("RGBA")
    draw = ImageDraw.Draw(image)

    # Optional: Use default PIL font (mobile-safe)
    font = ImageFont.load_default()
    text_position = (20, image.height - 50)
    draw.text(text_position, subtitle, fill="white", font=font)

    st.image(image, caption="🔍 Preview", use_column_width=True)

    # Export preview as PNG
    output = io.BytesIO()
    image.save(output, format="PNG")
    st.download_button("📥 Download Preview Image", output.getvalue(), file_name="clarity_preview.png")

    # Export Clarity Kit as zip
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, "a", zipfile.ZIP_DEFLATED) as zip_file:
        zip_file.writestr("subtitle.txt", subtitle)
        output.seek(0)
        zip_file.writestr("clarity_preview.png", output.read())
    zip_buffer.seek(0)

    st.download_button("📦 Download Clarity Kit (.zip)", zip_buffer, file_name="clarity_kit.zip")
else:
    st.info("Upload an image and enter a subtitle to begin.")
