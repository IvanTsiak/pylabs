import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as mpatches


def f1(x):
    return np.exp(x) + x * x - 2


def f2(x):
    return x * x * x - 2 * x


x = np.linspace(0, 1, 20)
y1 = f1(x)
y2 = f2(x)

fig, axes = plt.subplots()
axes.plot(x, y1,
          linestyle='--', marker='o',
          color=(0.5, 0.5, 1.0), label='$e^x+x^2-2$')
axes.plot(x, y2,
          linestyle='dotted', marker='x',
          color='#ef55a5', label='$x^3-2x$')
# LaTeX
axes.legend()
axes.set_xlabel('x', fontweight='bold')
axes.set_ylabel('y', rotation=0)
axes.set_title('Two graphics')
axes.annotate('cross point', (0.3, -0.57), (0, 0.5),
              arrowprops=dict(edgecolor='blue',  # alpha=0.3,
             arrowstyle=mpatches.ArrowStyle('->, head_length=0.7, head_width=0.3')), )
fig.savefig('5.jpg')
plt.show()
