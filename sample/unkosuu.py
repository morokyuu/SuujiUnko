
import numpy as np
import matplotlib.pyplot as plt

kazu = 98

k1000 = kazu // 1000 % 10
k100 = kazu // 100 % 10
k10 = kazu // 10 % 10
k1 = kazu % 10

def circular(kazu, r=50, center=(0,0)):
    th = np.linspace(0, np.pi * 2, kazu + 1)
    x = r * np.cos(th) + center[0]
    y = r * np.sin(th) + center[1]
    pos = [(int(p), int(q)) for p, q in zip(list(x), list(y))]
    return pos,x,y

if k1:
    pos1,x1,y1 = circular(k1)
    print(pos1)
if k10:
    pos10,x10,y10 = circular(k10,170)
    print(pos10)

fig,ax = plt.subplots()
ax.set_aspect("equal", adjustable="box")
ax.set_xlim([-300,300])
ax.set_ylim([-300,300])
ax.scatter(x1,y1)
ax.scatter(x10,y10)
plt.show()


print("unko")