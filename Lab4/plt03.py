import matplotlib.pyplot as plt

fig, axes = plt.subplots(2, 2,sharey=True)
fig.suptitle('Title for all')
axes[0, 0].set_title('Plot 1')
axes[0, 1].set_title('Plot 2')
axes[1, 0].set_title('Plot 3')

axes[0, 0].plot([1, 2, 7])
axes[0, 1].plot([1, 2, 3])
axes[1, 0].plot([1, 2, 3])
fig.subplots_adjust(hspace=0.4)
fig.savefig('3.jpg')
plt.show()
