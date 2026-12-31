
import cv2
import os

folder = os.path.dirname(os.path.abspath(__file__))
img = cv2.imread(os.path.join(folder, "input.png"))

if img is None:
    print("Image not loaded")
else:
    height, width = img.shape[:2]

    nearest = cv2.resize(img, (width*2, height*2),
                         interpolation=cv2.INTER_NEAREST)

    bilinear = cv2.resize(img, (width*2, height*2),
                          interpolation=cv2.INTER_LINEAR)

    bicubic = cv2.resize(img, (width*2, height*2),
                         interpolation=cv2.INTER_CUBIC)

    cv2.imshow("Nearest Neighbour", nearest)
    cv2.imshow("Bilinear", bilinear)
    cv2.imshow("Bicubic", bicubic)

    cv2.imwrite(os.path.join(folder, "nearest.jpg"), nearest)
    cv2.imwrite(os.path.join(folder, "bilinear.jpg"), bilinear)
    cv2.imwrite(os.path.join(folder, "bicubic.jpg"), bicubic)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
