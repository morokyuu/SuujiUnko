import numpy as np
import matplotlib.pyplot as plt

#th = complex(np.cos(360/10.0), np.sin(360/10.0))
th = complex(1,np.sqrt(3))
a = 1

p = np.array([a * np.pow(th,i) for i in range(10)])
x = p.real
y = p.imag

print(x,y)

#N = 8
#pitch = [i*360//N for i in range(N)]
#x = np.cos(pitch)
#y = np.sin(pitch)
#
plt.plot(x,y)
plt.show()