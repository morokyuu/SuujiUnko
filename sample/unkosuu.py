
import numpy as np
import matplotlib.pyplot as plt

kazu = 97

k10 = kazu // 10
k1 = kazu % 10

if k1:
    r = 20
    th = np.linspace(0, np.pi * 2, k1 + 1)
    x = r * np.cos(th)
    y = r * np.sin(th)
    pos = [(int(p), int(q)) for p, q in zip(list(x), list(y))]
    print(pos)
if k10:
    rx = np.linspace(-280, 280, k10)
    ry = np.array([80]*k10)
    rpos = [(int(p), int(q)) for p, q in zip(list(rx), list(ry))]

fig,ax = plt.subplots()
ax.set_aspect("equal", adjustable="box")
ax.set_xlim([-300,300])
ax.set_ylim([-300,300])
ax.scatter(x,y)
ax.scatter(rx,ry)
plt.show()


print("unko")