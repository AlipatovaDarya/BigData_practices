import pandas as pd
import matplotlib.pyplot as plt
import time
from sklearn.preprocessing import StandardScaler
import umap

data = pd.read_csv(
    '../pr4_Correlation_LinearRegression_AnalysisOfVariance/CO2_Emissions_Canada.csv')

numerical_features = [
    'Engine Size(L)', 'Cylinders',
    'Fuel Consumption City (L/100 km)', 'Fuel Consumption Hwy (L/100 km)',
    'Fuel Consumption Comb (L/100 km)', 'CO2 Emissions(g/km)'
]

X = data[numerical_features].values
X_scaled = StandardScaler().fit_transform(X)

n_neighbors_list = [5, 15, 30]
min_dist_list = [0.1, 0.5, 0.9]

for n_neighbors in n_neighbors_list:
    for min_dist in min_dist_list:
        start = time.time()
        reducer = umap.UMAP(n_neighbors=n_neighbors, min_dist=min_dist, random_state=42)
        X_umap = reducer.fit_transform(X_scaled)
        end = time.time()

        plt.figure(figsize=(12, 8))
        scatter = plt.scatter(X_umap[:, 0], X_umap[:, 1], c=data['CO2 Emissions(g/km)'], cmap='viridis', alpha=0.6)
        plt.colorbar(scatter, label='CO2 Emissions (g/km)')
        plt.title(f'UMAP Визуализация (n_neighbors={n_neighbors}, min_dist={min_dist}, время={end-start:.2f} с)')
        plt.show()