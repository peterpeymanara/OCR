#v2.1.0
import fitz
import pytesseract
import cv2
import numpy as np
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

#-----------------------------------
#مسیر فایل را به صورتی دستی اصاف کنید 
input_pdf = "input.pdf"
output_txt = "output.txt"
#------------------------------------
pdf = fitz.open(input_pdf)

all_text = []

for page_number, page in enumerate(pdf):

    print(f"Processing page {page_number + 1}")

    pix = page.get_pixmap(dpi=300)

    img = Image.frombytes(
        "RGB",
        [pix.width, pix.height],
        pix.samples
    )

    img = cv2.cvtColor(
        np.array(img),
        cv2.COLOR_RGB2GRAY
    )

    img = cv2.threshold(
        img, 0, 255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )[1]

    text = pytesseract.image_to_string(
        img,
        lang="fas+eng",
        config="--psm 3"
    )

    all_text.append(
        f"\n--- Page {page_number + 1} ---\n{text}"
    )

with open(output_txt, "w", encoding="utf-8") as f:
    f.write("\n".join(all_text))

print("OCR Completed!")









































