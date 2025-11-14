import plotly.graph_objs as go
import pandas as pd

data = pd.read_csv('CO2_Emissions_Canada.csv')
print(data.info())
print("\nПервые 5 строк:\n", data.head())
print("\nПропуски данных:\n", data.isna().sum())

grouped_data = data.groupby('Vehicle Class')['CO2 Emissions(g/km)'].mean().reset_index()

fig = go.Figure()
fig.add_trace(
  go.Bar(
    x=grouped_data['Vehicle Class'],
    y=grouped_data['CO2 Emissions(g/km)'],
    marker=dict(
      color=grouped_data['CO2 Emissions(g/km)'],
      coloraxis="coloraxis",
      line=dict(color='black', width=2)
    )
  )
)

fig.update_layout(
  title=dict(text='Средние выбросы CO2 по классам транспортных средств',font=dict(size=20),x=0.5,xanchor='center'),
  xaxis_title='Класс транспортного средства', xaxis_title_font_size=16,
  yaxis_title='Выбросы углекислого газа (г/км)', yaxis_title_font_size=16,
  xaxis_gridcolor='ivory', xaxis_gridwidth=2,
  yaxis_gridcolor='ivory', yaxis_gridwidth=2,
  xaxis_tickangle=315,
  xaxis_tickfont_size=14, yaxis_tickfont_size=14,
  autosize=True,height=700,width=None,
  margin=dict(l=10, r=10, t=80, b=120),
  coloraxis=dict(
    colorbar=dict(title='Выбросы CO₂, г/км',title_font_size=14)
  )
)

fig.show()
