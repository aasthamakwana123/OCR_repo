import cv2

from app.services.image_preprocessing import preprocess_image


image_path = "uploads/test_bill.jpeg"

processed_image = preprocess_image(image_path)

cv2.imwrite(
    "uploads/processed_bill.jpeg",
    processed_image
)

print("Image preprocessing completed successfully!")
print("Processed image saved in uploads/processed_bill.jpg")