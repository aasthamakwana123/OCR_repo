import cv2
import numpy as numpy
def preprocess_image(image_path: str):
    """
    Prepare a restaurant bill image for OCR.

    Steps:
    1. Read image
    2. Resize image if necessary
    3. Convert to grayscale
    4. Remove noise
    5. Apply adaptive thresholding

    Returns:
        Processed image as a NumPy array.
    """
    #step1: read original img.
    image = cv2.imread(image_path)
    if image is None: 
        raise ValueError("Unable to read the uploaded image")

    #step2: resize the image. 
    height, width = image.shape[:2]
    if width < 1500:
        scale = 1500 / width
        image = cv2.resize(
            image, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC
        )
    gray = cv2.cvtColor(
        image, cv2.COLOR_BGR2GRAY
    )
    #step4: remove noise
    denoised = cv2.GaussianBlur(
        gray, (3,3), 0
    )

    #step5: adaptive thresholding 
    processed = cv2.adaptiveThreshold(
        denoised, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 31, 11
    )
    return processed

