import pandas as pd
import plotly.express as px
from dash import Input, Output

from app import app

DATA_PATH = "datas/avocado.csv"
MAIN_REGIONS = ["MidSouth", "Northeast", "SouthCentral", "Southeast", "TotalUS", "West"]

df = pd.read_csv(DATA_PATH)
df["Date"] = pd.to_datetime(df["Date"])


@app.callback(
    Output("graph-total", "figure"),
    Output("graph-region", "figure"),
    Input("select-region", "value"),
)
def update_page1(selected_region):
    dff_main = df[df["region"].isin(MAIN_REGIONS)]
    dff_region = df[df["region"] == selected_region]

    fig_total = px.line(
        dff_main,
        x="Date",
        y="Total Volume",
        color="region",
        title="Quantités vendues - Régions principales"
    )
    fig_total.update_layout(margin=dict(l=20, r=20, t=50, b=20))

    fig_region = px.line(
        dff_region,
        x="Date",
        y="Total Volume",
        title=f"Quantités vendues - {selected_region}"
    )
    fig_region.update_layout(margin=dict(l=20, r=20, t=50, b=20))

    return fig_total, fig_region