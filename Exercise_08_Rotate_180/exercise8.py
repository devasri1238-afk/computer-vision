import cv2
import os

folder = os.path.dirname(os.path.abspath(__file__))
img = cv2.imread(os.path.join(folder, "input.png"))

if img is None:
    print("Image not loaded")
else:
    rotated = cv2.rotate(img, cv2.ROTATE_180)

    cv2.imwrite(os.path.join(folder, "rotated_180.jpg"), rotated)

    print("Original dimensions:", img.shape)
    print("Rotated dimensions :", rotated.shape)

    if img.shape == rotated.shape:
        print("Verified: dimensions are the same after 180 degree rotation")
    else:
        print("Dimensions are different")

    cv2.imshow("Original Image", img)
    cv2.imshow("Rotated 180 Clockwise", rotated)

    print("Press any key on an image window to close")
    cv2.waitKey(0)
    cv2.destroyAllWindows()
