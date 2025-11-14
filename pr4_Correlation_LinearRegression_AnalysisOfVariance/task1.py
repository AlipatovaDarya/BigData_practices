import numpy as np
import matplotlib.pyplot as plt


days = ['Понедельник', 'Вторник', 'Среда', 'Четверг', 'Пятница']
street = np.array([80, 98, 75, 91, 78])
garage = np.array([100, 82, 105, 89, 102])

correlation = np.corrcoef(street, garage)[0, 1]
p_value = np.corrcoef(street, garage)[0, 0]
print(f"Корреляция Пирсона между 'Улица' и 'Гараж': {correlation:.4f}")

plt.figure(figsize=(6, 4))
plt.grid(True, alpha=0.3)
plt.scatter(street, garage, color='crimson', alpha=0.7)
plt.title('Диаграмма рассеяния: Уличная стоянка vs Подземный гараж', fontsize=14, pad=20)
plt.xlabel('Количество автомобилей на улице', fontsize=12)
plt.ylabel('Количество автомобилей в гараже', fontsize=12)
plt.show()