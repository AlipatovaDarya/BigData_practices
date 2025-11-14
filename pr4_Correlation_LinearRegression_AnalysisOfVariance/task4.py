import pandas as pd
from scipy import stats
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy.stats import f

data = pd.read_csv("insurance.csv")
data.drop_duplicates()

data["region"] = data["region"].astype(str).str.strip().str.lower()
data["sex"] = data["sex"].astype(str).str.strip().str.lower()
data = data.dropna(subset=["bmi","region","sex"])

regions_unique = sorted(data["region"].unique().tolist())
print(f"Уникальные регионы: {regions_unique}")


alpha = 0.05
groups = [grp["bmi"].values for _, grp in data.groupby("region")]
anova1 = stats.f_oneway(*groups)

print(f"ANOVA Scipy:\nF: {anova1.statistic}, p-value:{anova1.pvalue}")

k = len(groups)
n = sum(len(group) for group in groups)

df_between = k - 1
df_within = n - k
f_critical = f.ppf(1 - alpha, df_between, df_within)
print(f"F critical={f_critical}")



model1 = smf.ols("bmi ~ region", data=data).fit()
anova_table1 = sm.stats.anova_lm(model1, typ=2)
display(anova_table1.round(2))

f_stat = anova_table1['F']['region']
p_value = anova_table1['PR(>F)']['region']

df_between = anova_table1['df']['region']
df_residual = anova_table1['df']['Residual']

alpha = 0.05
f_critical = f.ppf(1 - alpha, df_between, df_residual)

print(f"F-статистика: {f_stat:.4f}")
print(f"p-value: {p_value:.6f}")
print(f"F-критическое (α={alpha}, df={df_between},{df_residual}): {f_critical:.4f}")

