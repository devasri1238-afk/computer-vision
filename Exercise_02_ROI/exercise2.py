
import cv2
import os

folder = os.path.dirname(os.path.abspath(__file__))
img = cv2.imread(os.path.join(folder, "input.png"))

if img is None:
    print("Image not loaded")
else:
    roi = cv2.selectROI("Select ROI", img)
    x, y, w, h = roi

    if w > 0 and h > 0:
        cropped = img[y:y+h, x:x+w]
        result = img.copy()

        result[0:h, 0:w] = cropped

        cv2.imshow("Original Image", img)
        cv2.imshow("ROI Output", result)

        cv2.imwrite(os.path.join(folder, "roi_output.jpg"), result)

        cv2.waitKey(0)
        cv2.destroyAllWindows()
    else:
        print("ROI not selected")


