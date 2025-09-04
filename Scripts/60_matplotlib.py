import matplotlib

# Engine non interattivo
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.plot([1, 2, 3, 4], [10, 20, 25, 30])
plt.title("Saved to PNG")
plt.savefig("plot.png")
plt.close()

# Engine interattivo (TkAgg)
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt

plt.plot([1, 2, 3, 4], [10, 20, 25, 30])
plt.title("Interactive Plot (GUI)")
plt.show()
