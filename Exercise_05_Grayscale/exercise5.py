import cv2
import os

folder = os.path.dirname(os.path.abspath(__file__))
img = cv2.imread(os.path.join(folder, "input.png"))

if img is None:
    print("Image not loaded")
else:
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    cv2.imwrite(os.path.join(folder, "grayscale.jpg"), gray)

    cv2.imshow("Colour Image", img)
    cv2.imshow("Grayscale Image", gray)

    print("Press any key on an image window to close")
    cv2.waitKey(0)
    cv2.destroyAllWindows()
