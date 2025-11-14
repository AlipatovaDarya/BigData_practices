import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv(
    '../pr4_Correlation_LinearRegression_AnalysisOfVariance/CO2_Emissions_Canada.csv')
parameters = ['Fuel Consumption Comb (L/100 km)', 'Fuel Consumption City (L/100 km)', 'Fuel Consumption Hwy (L/100 km)']
parameter_titles = ['Общий расход топлива (л/100 км)', 'Расход топлива в городе (л/100 км)', 'Расход топлива на трассе (л/100 км)']
colors = ['crimson', 'blue', 'green']
markers = ['o', 's', '^']

plt.figure(figsize=(14, 8))
sampled_data = data.iloc[::300].copy()

for i, (param, param_name, color, marker) in enumerate(zip(parameters, parameter_titles, colors, markers)):
    sorted_data = sampled_data.sort_values(param)
    plt.plot(
        sorted_data[param],
        sorted_data['CO2 Emissions(g/km)'], marker=marker, linewidth=2,
        color=color, markeredgecolor='black', markeredgewidth=2,
        markerfacecolor='white', label=param_name
    )

plt.grid(True, color='mistyrose', linewidth=2)
plt.title('Зависимость выбросов CO2 от видов расхода топлива', fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Расход топлива (л/100 км)', fontsize=12)
plt.ylabel('Выбросы CO2 (г/км)', fontsize=12)
plt.legend(loc='upper left', fontsize=11)

plt.show()