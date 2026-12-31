import cv2
import os

folder = os.path.dirname(os.path.abspath(__file__))
img = cv2.imread(os.path.join(folder, "input.png"))

if img is None:
    print("Image not loaded")
else:
    height, width = img.shape[:2]

    half = cv2.resize(img, (width // 2, height // 2),
                      interpolation=cv2.INTER_AREA)
    twice = cv2.resize(img, (width * 2, height * 2),
                       interpolation=cv2.INTER_CUBIC)

    cv2.imwrite(os.path.join(folder, "half.jpg"), half)
    cv2.imwrite(os.path.join(folder, "twice.jpg"), twice)

    print("Original size (height, width):", img.shape[:2])
    print("Half size     (height, width):", half.shape[:2])
    print("Twice size    (height, width):", twice.shape[:2])
    print()
    print("Comparison of visual quality:")
    print("Half  : fine details are lost because pixels are removed.")
    print("Twice : image is bigger but looks softer; no new detail is added.")

    cv2.imshow("Original Image", img)
    cv2.imshow("Half Size", half)
    cv2.imshow("Twice Size", twice)

    print("Press any key on an image window to close")
    cv2.waitKey(0)
    cv2.destroyAllWindows()
