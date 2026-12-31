import cv2
import numpy as np
import os

folder = os.path.dirname(os.path.abspath(__file__))
img = cv2.imread(os.path.join(folder, "input.png"))

if img is None:
    print("Image not loaded")
else:
    b, g, r = cv2.split(img)
    zero = np.zeros_like(b)

    channels = [("Red", r, cv2.merge([zero, zero, r]), (0, 0, 255)),
                ("Green", g, cv2.merge([zero, g, zero]), (0, 180, 0)),
                ("Blue", b, cv2.merge([b, zero, zero]), (255, 0, 0))]

    for name, channel, colour_image, colour in channels:
        hist = cv2.calcHist([channel], [0], None, [256], [0, 256]).flatten()
        peak = int(hist.max())
        heights = hist * 300 / peak

        # White canvas for the graph
        plot = np.full((380, 580, 3), 255, np.uint8)
        for i in range(256):
            x = 50 + i * 2
            cv2.rectangle(plot, (x, 340), (x + 1, 340 - int(heights[i])), colour, -1)

        # Axis lines and labels
        cv2.line(plot, (50, 340), (562, 340), (0, 0, 0), 1)
        cv2.line(plot, (50, 340), (50, 35), (0, 0, 0), 1)
        font = cv2.FONT_HERSHEY_SIMPLEX
        cv2.putText(plot, name + " Histogram (max count " + str(peak) + ")",
                    (50, 25), font, 0.6, (0, 0, 0), 1)
        cv2.putText(plot, "0", (45, 358), font, 0.4, (0, 0, 0), 1)
        cv2.putText(plot, "255", (545, 358), font, 0.4, (0, 0, 0), 1)
        cv2.putText(plot, "Pixel intensity", (250, 372), font, 0.5, (0, 0, 0), 1)

        cv2.imwrite(os.path.join(folder, name.lower() + "_channel.jpg"), colour_image)
        cv2.imwrite(os.path.join(folder, name.lower() + "_histogram.jpg"), plot)

        cv2.imshow(name + " Channel", colour_image)
        cv2.imshow(name + " Histogram", plot)

    cv2.imshow("Original Image", img)

    print("Press any key on an image window to close")
    cv2.waitKey(0)
    cv2.destroyAllWindows()
