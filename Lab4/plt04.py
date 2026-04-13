import matplotlib.pyplot as plt
import numpy as np

def f1(x):
    return np.exp(x) + x * x - 2

def f2(x):
    return x * x * x - 2 * x

x = np.linspace(0, 1, 21)
y1 = f1(x)
y2 = f2(x)

fig, axes = plt.subplots()
axes.plot(x, y1)
axes.plot(x, y2)
fig.savefig('4.jpg')
plt.show()
