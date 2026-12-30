import pandas as pd
import matplotlib.pyplot as plt
x = [1, 2, 3, 4]
a = [10, 20, 30, 40]
b = [40, 30, 20, 10]

plt.subplot(1, 2, 1)
plt.plot(x, a)
plt.title("Graph A")

plt.subplot(1, 2, 2)
plt.plot(x, b)
plt.title("Graph B")

plt.show()
