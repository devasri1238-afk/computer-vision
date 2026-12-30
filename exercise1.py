
import cv2
import os

folder = os.path.dirname(os.path.abspath(__file__))
img = cv2.imread(os.path.join(folder, "input.png"))

if img is None:
    print("Image not loaded")
else:
    r90 = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
    r180 = cv2.rotate(img, cv2.ROTATE_180)
    r270 = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

    cv2.imshow("90 Degree", r90)
    cv2.imshow("180 Degree", r180)
    cv2.imshow("270 Degree", r270)

    cv2.imwrite(os.path.join(folder, "rotation_90.jpg"), r90)
    cv2.imwrite(os.path.join(folder, "rotation_180.jpg"), r180)
    cv2.imwrite(os.path.join(folder, "rotation_270.jpg"), r270)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
