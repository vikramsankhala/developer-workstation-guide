import cv2, numpy as np
sharp=(np.indices((100,100)).sum(0)//10%2*255).astype(np.uint8)
blur=cv2.GaussianBlur(sharp,(15,15),0)
v=lambda i: cv2.Laplacian(i,cv2.CV_64F).var()
print(v(sharp)>5*v(blur))
