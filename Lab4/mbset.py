import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib as mpl
from PIL import Image

cmap = mpl.colormaps['plasma']


def f(x0, y0):
    x = 0
    y = 0
    i = 0
    N = 20
    while x * x + y * y < 4 and i < N:
        x, y = x * x - y * y + x0, 2 * x * y + y0
        i += 1
    return i / N


# im = Image(480, 640)
# im.save('1.png')

xdim = (-2, 0.47)
ydim = (-1.12, 1.12)
x, y = np.meshgrid(np.linspace(*xdim, 200), np.linspace(*ydim, 200))

ii = list(f(*el) for el in zip(x.flatten(), y.flatten()))
c = cmap(ii)

fig, axes = plt.subplots(1)
axes.set_title('множина Мандельброта', color='magenta')
for px, py, pc in zip(x.flatten(), y.flatten(), c):
    axes.plot(px, py, mfc=pc, mec=pc, marker='o', mew=1.0, ms=2.0, linestyle=None)

plt.show()
