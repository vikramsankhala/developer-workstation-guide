import cv2, numpy as np
for name, img in (("covered", np.full((90,160,3),3,np.uint8)), ("room", np.random.default_rng(0).integers(40,200,(90,160,3)).astype(np.uint8))):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY); print(name, "dark" if g.mean() < 15 else "ok")
