import easyocr
import cv2
import numpy as np
import pdfplumber
from PIL import Image
from pdf2image import convert_from_bytes

# =========================================================
# LOAD OCR MODEL
# =========================================================
reader = easyocr.Reader(['en'])

# =========================================================
# IMAGE TO TEXT
# =========================================================
def image_to_text(image):

    img = np.array(image)

    # Convert RGB to BGR
    img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)

    # OCR Extraction
    result = reader.readtext(img, detail=0)

    text = " ".join(result)

    return text

# =========================================================
# PDF TO TEXT
# =========================================================
def pdf_to_text(file):

    text = ""

    try:
        # FIRST TRY NORMAL PDF TEXT EXTRACTION
        with pdfplumber.open(file) as pdf:

            for page in pdf.pages:

                extracted = page.extract_text()

                if extracted:
                    text += extracted + "\n"

        # IF TEXT FOUND → RETURN
        if text.strip():
            return text

    except:
        pass

    # =====================================================
    # OCR FALLBACK FOR SCANNED PDFs
    # =====================================================
    try:

        pages = convert_from_bytes(file.read())

        for page in pages:

            img = np.array(page)

            result = reader.readtext(img, detail=0)

            text += " ".join(result) + "\n"

    except Exception as e:

        text = f"OCR Error: {str(e)}"

    return text

# =========================================================
# MAIN EXTRACT FUNCTION
# =========================================================
def extract_text(file):

    if file is None:
        return ""

    file_type = file.type

    # IMAGE FILES
    if file_type in [
        "image/png",
        "image/jpeg",
        "image/jpg"
    ]:

        image = Image.open(file)

        return image_to_text(image)

    # PDF FILES
    elif file_type == "application/pdf":

        return pdf_to_text(file)

    return ""