import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

df = pd.read_csv("timecovid.csv")
df["DateReported"] = pd.to_datetime(df["DateReported"])
df_dates = df.groupby("DateReported").sum()
F1 = go.Figure()
F1.add_trace(go.Scatter(x=df_dates.index,y=df_dates["Cumulative_cases"],line_color='red'))
F1.write_html('Figure1.html',auto_open = True)
F2 = go.Figure()
F2.add_trace(go.Scatter(x=df_dates.index,y=df_dates["Cumulative_deaths"],line_color='blue'))
F2.write_html('Figure2.html',auto_open = True)