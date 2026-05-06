import cv2

img = cv2.imread('logo.jpg')

if img is None:
    print("Error: Image not found.")
else:
    print("Type of img:", type(img))
    print("Array of img:", img)
