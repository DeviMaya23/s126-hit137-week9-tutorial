import cv2

img = cv2.imread('cat.jpg')
if img is None:
    print("Error: Image not found.")
else:

    cv2.imshow("Original Image", img)
    cv2.waitKey(0)

    grayscale = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gaussian_blur = cv2.GaussianBlur(grayscale, (5, 5), 0)
    edges = cv2.Canny(gaussian_blur, 50, 150)

    cv2.imshow("Edges", edges)
    cv2.waitKey(0)
