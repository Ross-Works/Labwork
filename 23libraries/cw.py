x = [-4, -3, -2, -1, 0, 1, 2, 3, 4]
y= []

for x_value in x:
    y_value = x_value ** 2 
    y.append(y_value)

import matplotlib.pyplot as plt
fig, ax = plt.subplots()
ax.plot(x,y)
ax.set_title("Plot of y=x^2")
ax.set_xlabel("X Values")
ax.set_ylabel("Y Values")
ax.grid()
plt.show()