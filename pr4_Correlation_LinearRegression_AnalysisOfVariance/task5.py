from itertools import combinations
import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats
from statsmodels.stats.multicomp import pairwise_tukeyhsd
import statsmodels.api as sm
import statsmodels.formula.api as smf

data = pd.read_csv("insurance.csv")
data.drop_duplicates()

data["region"] = data["region"].astype(str).str.strip().str.lower()
data["sex"] = data["sex"].astype(str).str.strip().str.lower()
data = data.dropna(subset=["bmi", "region", "sex"])

regions = data["region"].unique()
pairs = list(combinations(regions, 2))

results = []

for region1, region2 in pairs:
    bmi1 = data[data["region"] == region1]["bmi"]
    bmi2 = data[data["region"] == region2]["bmi"]

    t_stat, p_val = stats.ttest_ind(bmi1, bmi2, equal_var=False)

    results.append({
        "region1": region1,
        "region2": region2,
        "t_statistic": t_stat,
        "p_value": p_val
    })

results_df = pd.DataFrame(results)

num_comparisons = len(pairs)
results_df["p_bonferroni"] = results_df["p_value"] * num_comparisons
results_df["p_bonferroni"] = results_df["p_bonferroni"].clip(upper=1.0)

results_df["is_significant"] = results_df["p_bonferroni"] < 0.05

display(results_df.round(6))

tukey = pairwise_tukeyhsd(endog=data["bmi"].values,
                          groups=data["region"].values, alpha=0.05)
tukey_df = pd.DataFrame(
    data=tukey._results_table.data[1:],
    columns=tukey._results_table.data[0]
)
display(tukey_df)

fig = tukey.plot_simultaneous()
plt.title("Тьюки: BMI по регионам")
plt.xlabel("Средняя разница")
plt.show()

model2 = smf.ols("bmi ~ region + sex + region:sex", data=data).fit()
anova_table2 = sm.stats.anova_lm(model2, typ=2)
display(anova_table2.round(6))

data["region_sex"] = data["region"].astype(str) + "_" + data["sex"].astype(str)
tukey_rs = pairwise_tukeyhsd(endog=data["bmi"].values,
                             groups=data["region_sex"].values, alpha=0.05)
tukey_rs_df = pd.DataFrame(data=tukey_rs._results_table.data[1:],
                           columns=tukey_rs._results_table.data[0])
display(tukey_rs_df)

fig1 = tukey_rs.plot_simultaneous()
plt.title("Тьюки: BMI по сочетаниям region*sex")
plt.xlabel("Средняя разница")
plt.tight_layout()
plt.show()
