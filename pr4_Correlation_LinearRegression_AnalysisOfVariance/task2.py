import pandas as pd
import numpy as np

data = pd.read_csv('CO2_Emissions_Canada.csv')
data.head()

data.isna().sum()

numeric_columns = data.select_dtypes(include=[np.number])
corr_with_fuel_type = numeric_columns.drop(columns=["CO2 Emissions(g/km)"])
corr_with_fuel_type = corr_with_fuel_type.corrwith(numeric_columns["CO2 Emissions(g/km)"])
corr_with_fuel_type = corr_with_fuel_type
corr_df = corr_with_fuel_type.to_frame("correlation to CO2 Emissions").reset_index()
display(corr_df.style.background_gradient(cmap='coolwarm'))
