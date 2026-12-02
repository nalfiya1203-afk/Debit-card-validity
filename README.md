# 💳 Debit Card Expiry Checker

A Streamlit web app that tells you whether a debit card is **expired or not expired**.

## Features
- Accepts the expiry date in any format: `08/27`, `8-27`, `08/2027`, `0827`
- Converts every format to the standard `MM/YY`
- Uploads a card image and reads the expiry date automatically
- Uses OpenCV (grayscale, resize, contrast) to improve OCR accuracy
- Lets you correct the detected date if OCR makes a mistake
- Treats a card as valid until the **last day** of its expiry month

## Tech Stack
Python, Streamlit, OpenCV, EasyOCR (or Tesseract), Pillow, NumPy

## How to Run
pip install streamlit easyocr opencv-python-headless pillow numpy
streamlit run app.py

## How It Works
Image -> OpenCV preprocessing -> OCR -> regex finds the date -> check against today's date -> Expired / Not expired

## Privacy
Only the expiry date is used. Images are processed in memory and are not saved.
Do not upload photos that show your CVV or full card number.
