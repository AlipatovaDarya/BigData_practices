import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


data = pd.read_csv('CO2_Emissions_Canada.csv')


most_correlated = 'Fuel Consumption City (L/100 km)'
X = data[most_correlated].values
y = data['CO2 Emissions(g/km)'].values

def mserror(X, w1, w0, y):
    y_pred = w1 * X + w0
    return np.mean((y - y_pred) ** 2)

def gradient_mse(X, w1, w0, y):
    y_pred = w1 * X + w0
    error = y - y_pred
    grad_w0 = -2 * np.mean(error)
    grad_w1 = -2 * np.mean(error * X)
    return np.array([grad_w0, grad_w1])

w0 = 0
w1 = 0
learning_rate = 0.001
n = 100000
epsilon = 0.0001

for i in range(n):
    grad = gradient_mse(X, w1, w0, y)
    w0_new = w0 - learning_rate * grad[0]
    w1_new = w1 - learning_rate * grad[1]

    if (abs(w0_new - w0) < epsilon and abs(w1_new - w1) < epsilon):
        break

    w0, w1 = w0_new, w1_new

final_mse = mserror(X, w1, w0, y)

print(f"Наклон (w1): {w1:.4f}")
print(f"Сдвиг (w0): {w0:.4f}")
print(f"MSE: {final_mse:.4f}")


plt.figure(figsize=(10, 6))
plt.scatter(X, y, alpha=0.7)
x_line = np.linspace(X.min(), X.max(), 100)
y_line = w1 * x_line + w0
plt.plot(x_line, y_line, 'r-', linewidth=2)
plt.xlabel(most_correlated)
plt.ylabel('CO2 Emissions(g/km)')
plt.title(f'Линейная регрессия: CO2 Emissions vs {most_correlated}')
plt.grid(True, alpha=0.3)
plt.show()