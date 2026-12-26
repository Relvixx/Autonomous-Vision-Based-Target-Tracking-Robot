import cv2
import numpy as np

image = np.full((1086, 1448, 3), 180, dtype=np.uint8)

image[100:110, 100:110] = (0, 255, 0)

cv2.imwrite("experiments/m2/test_images/small_green_target.png", image)