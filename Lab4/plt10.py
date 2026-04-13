import matplotlib.pyplot as plt
import numpy as np
from numpy.random import default_rng

x = np.linspace(0, 1, 11)
x, y = np.meshgrid(x, x)
rng = default_rng()
sizes = [rng.integers(50, 500) for _ in range(x.size)]
colors = [(el - 50) / 500 for el in sizes]

fig, axes = plt.subplots()
axes.scatter(x, y, s=sizes, c=colors, alpha=0.5, cmap='viridis')  # 'viridis') color map turbo
# axes.scatter(x, y, s=z, color='blue', alpha=0.5)
fig.tight_layout()
plt.show()
