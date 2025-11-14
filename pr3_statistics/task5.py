import pandas as pd
import matplotlib.pyplot as plt
from sklearn.manifold import TSNE
from sklearn.preprocessing import StandardScaler
import time

data = pd.read_csv(
    '../pr4_Correlation_LinearRegression_AnalysisOfVariance/CO2_Emissions_Canada.csv')

numerical_features = [
    'Engine Size(L)',
    'Fuel Consumption City (L/100 km)',
    'Fuel Consumption Hwy (L/100 km)',
    'CO2 Emissions(g/km)'
]

X = data[numerical_features].values

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

perplexities = [5, 20, 50]

for perplexity in perplexities:
    start = time.time()
    tsne = TSNE(n_components=2, perplexity=perplexity, random_state=42, init="random")
    X_tsne = tsne.fit_transform(X_scaled)
    end = time.time()

    plt.figure(figsize=(12, 8))
    scatter = plt.scatter(X_tsne[:, 0], X_tsne[:, 1], c=data['CO2 Emissions(g/km)'], cmap='viridis', alpha=0.6)
    plt.title(f't-SNE Визуализация (perplexity={perplexity}, time={end-start}s)')
    plt.show()
