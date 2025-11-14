import plotly.graph_objs as go
import pandas as pd

data = pd.read_csv(
    '../pr4_Correlation_LinearRegression_AnalysisOfVariance/CO2_Emissions_Canada.csv')
all_classes = data.groupby('Vehicle Class')['CO2 Emissions(g/km)'].mean()
top10 = all_classes.nlargest(10)
others_classes = all_classes[~all_classes.index.isin(top10.index)]
others_mean = others_classes.mean()

fig = go.Figure()
fig.add_trace(
    go.Pie(
        labels=list(top10.index) + ['Other'],
        values=list(top10.values) + [others_mean],
        marker=dict(line=dict(color='black', width=2))
    )
)

fig.update_layout(
  title=dict(
      text='Выбросы CO2 по классам транспортных средств',
      font=dict(size=20),
      x=0.5,
      xanchor='center'
      ),
)

fig.show()
