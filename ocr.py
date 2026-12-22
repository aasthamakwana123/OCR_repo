import cv2
import pytesseract
from app.services.gst_text_detection import (
    detect_gst_status,
    detect_gst_structure
)
from app.config import configure_tesseract, OCR_LANGUAGE


# STEP 1: Configure Tesseract
configure_tesseract()


# STEP 2: Read the preprocessed bill
image_path = "uploads/processed_bill.jpeg"

image = cv2.imread(image_path)

if image is None:
    raise FileNotFoundError(
        f"Processed bill image not found: {image_path}"
    )


# STEP 3: Extract complete text
extracted_text = pytesseract.image_to_string(
    image,
    lang=OCR_LANGUAGE
)

print("\n========== OCR TEXT EXTRACTION ==========\n")
print(extracted_text)


# STEP 4: Extract individual words and their details
ocr_data = pytesseract.image_to_data(
    image,
    lang=OCR_LANGUAGE,
    output_type=pytesseract.Output.DICT
)


# STEP 5: Display word-level information
print("\n========== WORD-LEVEL OCR DETAILS ==========\n")

for i in range(len(ocr_data["text"])):

    word = ocr_data["text"][i].strip()
    confidence = float(ocr_data["conf"][i])

    if word and confidence >= 0:

        print(
            f"Word: {word:<20} "
            f"Confidence: {confidence:>5.2f}% "
            f"Position: ({ocr_data['left'][i]}, "
            f"{ocr_data['top'][i]})"
        )
#step6: detect gst intrusion status
gst_status = detect_gst_status(extracted_text)
print("\n ======= GST TEXT DETECTION. =======\n")
print("Detected GST status: ",gst_status)

# STEP 7: Invoice structure detection

gst_structure = detect_gst_structure(extracted_text)

print("\n========== STRUCTURE-BASED GST DETECTION ==========")
print("Detected GST Structure:", gst_structure)

print("\n========== OCR COMPLETED ==========")