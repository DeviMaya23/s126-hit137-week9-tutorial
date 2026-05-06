import cv2
import matplotlib.pyplot as plt

img = cv2.imread('dog.jpg')

if img is None:
    print("Error: Image not found.")
else:
    plt.imshow(img)
    plt.title('Non Converted Image')
    plt.show()
    # the image colour is off because opencv reads image in BGR
    # matplotlib reads in RGB
    plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    plt.title('Converted Image')
    plt.show()