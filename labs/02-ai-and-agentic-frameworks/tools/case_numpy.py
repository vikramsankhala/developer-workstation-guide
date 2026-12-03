import numpy as np
docs = np.array([[1,0,0],[0.6,0.8,0],[0,0,1]], float)
q = np.array([0.7,0.7,0])
sim = docs @ q / (np.linalg.norm(docs,axis=1)*np.linalg.norm(q))
print(sim.round(3), "best =", sim.argmax())
