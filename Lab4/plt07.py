import matplotlib.pyplot as plt
import matplotlib.lines as mlines
import matplotlib.patches as mpatches

fig, axes = plt.subplots()
axes.add_line(mlines.Line2D([0, 1], [0, 2], linewidth=2.0, color='red'))
axes.add_patch(mpatches.Circle([1, 1], radius=0.75, linewidth=2.0, color='blue', fill=False))
axes.add_patch(mpatches.Rectangle([0.5, 0.75], 0.4, 0.2,
                                  linewidth=2.0, edgecolor='green', fill=True,
                                  facecolor='orange', alpha=0.4))

axes.axis('off')
axes.set_aspect('equal')
axes.set_xlim([-0.1, 2.1])
axes.set_ylim([-0.1, 2.1])
fig.savefig('7.jpg')
plt.show()
