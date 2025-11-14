from sklearn.datasets import fetch_california_housing

# Task 10
data = fetch_california_housing(as_frame=True)
df = data.frame
filtered = df.loc[(df['HouseAge'] > 50) & (df['Population'] > 2500)]

# Task 11
min = df['MedHouseVal'].min()
max = df['MedHouseVal'].max()

# Task 12
def print_mean(x):
  print(f"{x.name}: {x.mean()}")

df.apply(print_mean)