import streamlit as st
import cv2
import pytesseract
import numpy as np
import re

from PIL import Image
from datetime import datetime


# Tesseract OCR installation path
pytesseract.pytesseract.tesseract_cmd = (r'C:\Program Files\Tesseract-OCR\tesseract.exe')


# Streamlit page configuration
st.set_page_config(page_title="Debit Card Expiry Detection")


# Application title
st.title("Debit Card Expiry Detection")

st.write("Upload your debit card image to check ""whether the card is expired or valid.")


# Image preprocessing function
def preprocess_image(image):

    # Convert PIL image to NumPy array
    img = np.array(image)

    # Convert RGB to grayscale
    gray = cv2.cvtColor(
        img,
        cv2.COLOR_RGB2GRAY
    )

    # Resize image proportionally
    gray = cv2.resize(gray,(224,224))

    return gray


# OCR text extraction function
def extract_text(image):

    # Preprocess image
    processed = preprocess_image(image)

    # Extract text using Tesseract OCR
    text = pytesseract.image_to_string(processed)

    # Print OCR output in terminal
    print("OCR Output:")
    print(text)

    return text


# Expiry date extraction function
def find_expiry_date(text):

    # Match MM/YY, MM/YYYY, MM-YY, MM-YYYY
    pattern = (
        r'(?<!\d)'
        r'(0[1-9]|1[0-2])'
        r'\s*[/\-]\s*'
        r'(\d{2}|\d{4})'
        r'(?!\d)'
    )

    matches = re.findall(pattern, text)

    if matches:

        month, year = matches[0]

        # Convert two-digit year into four-digit year
        if len(year) == 2:
            year = "20" + year

        return int(month), int(year)

    return None


# Expiry validation function
def check_expiry(month, year):

    today = datetime.today()

    # Compare expiry date with current month
    if (year, month) < (today.year, today.month):

        return "EXPIRED"

    else:

        return "VALID"


# Upload card image
uploaded_file = st.file_uploader(
    "Upload Debit Card Image",
    type=["jpg", "jpeg", "png"]
)


if uploaded_file is not None:

    # Read uploaded image
    image = Image.open(uploaded_file).convert("RGB")

    # Display uploaded image
    st.subheader("Uploaded Debit Card")

    st.image(
        image,
        caption="Uploaded Card",
        width=450
    )

    # Detect button
    if st.button("Detect Expiry Date"):


                # Extract OCR text
                extracted_text = extract_text(image)

                # Find expiry date
                expiry = find_expiry_date(extracted_text)

                if expiry is not None:

                    month, year = expiry

                    st.subheader("Expiry Date")

                    st.write(
                        f"Detected Date: **{month:02d}/{year}**"
                    )

                    # Check expiry
                    result = check_expiry(month, year)

                    if result == "EXPIRED":

                        st.error(
                            "❌ DEBIT CARD IS EXPIRED"
                        )

                    else:

                        st.success(
                            "✅ DEBIT CARD IS VALID"
                        )

                else:

                    st.warning(
                        "Expiry date not detected. "
                        "Please upload a clearer card image."
                    )
