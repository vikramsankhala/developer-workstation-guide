import cv2, numpy as np
img = np.zeros((200,300),np.uint8); quad = np.float32([[40,30],[260,50],[250,180],[30,160]])
cv2.fillConvexPoly(img, quad.astype(int), 255)
M = cv2.getPerspectiveTransform(quad, np.float32([[0,0],[299,0],[299,199],[0,199]]))
print((cv2.warpPerspective(img,M,(300,200))>127).mean().round(2))
