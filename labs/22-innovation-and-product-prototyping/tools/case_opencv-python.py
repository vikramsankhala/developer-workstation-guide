import cv2, numpy as np
f=np.zeros((120,160),np.uint8); cv2.circle(f,(40,60),15,255,-1); cv2.circle(f,(110,60),15,255,-1)
print(len(cv2.findContours(f,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0]))
