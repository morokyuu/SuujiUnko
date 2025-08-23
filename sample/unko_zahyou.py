import numpy as np
import matplotlib.pyplot as plt

def rot(th):
    return np.array([
        [np.cos(th), np.sin(th), 0],
        [np.sin(th), np.cos(th), 0],
        [0,0,1]
    ])

#th = np.linspace(0,np.pi,5)
#p = np.array([1,0,0]) @ rot(th)
#print(p)

kazu = 3
x = np.linspace(0, 300.0, kazu)
y = np.array([100.0] * kazu)
a = [(int(p),int(q)) for p,q in zip(x,y)]

#N = 8
#pitch = [i*360//N for i in range(N)]
#x = np.cos(pitch)
#y = np.sin(pitch)
#
plt.scatter(x,y)
plt.show()
