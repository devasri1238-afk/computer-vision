import cv2
import os

folder = os.path.dirname(os.path.abspath(__file__))
img = cv2.imread(os.path.join(folder, "input.png"))

if img is None:
    print("Image not loaded")
else:
    # 270 degrees clockwise is the same as 90 degrees anticlockwise
    rotated = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

    cv2.imwrite(os.path.join(folder, "rotated_270.jpg"), rotated)
    print("Original size (height, width):", img.shape[:2])
    print("Rotated size  (height, width):", rotated.shape[:2])

    cv2.imshow("Original Image", img)
    cv2.imshow("Rotated 270 Clockwise", rotated)

    print("Press any key on an image window to close")
    cv2.waitKey(0)
    cv2.destroyAllWindows()
