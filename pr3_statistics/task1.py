import pandas as pd


data = pd.read_csv('CO2_Emissions_Canada.csv')
print(data.info())
print("\nПервые 5 строк:\n", data.head())
print("\nПропуски данных:\n", data.isna().sum())