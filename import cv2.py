import cv2
import numpy as np

img = cv2.imread('WhatsApp Image 2026-02-25 at 8.15.49 PM.jpeg')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blurred = cv2.GaussianBlur(gray, (5,5), 0)
edges = cv2.Canny(blurred, 150, 150)
cv2.imshow('Edges', edges)
cv2.waitKey(0)

2