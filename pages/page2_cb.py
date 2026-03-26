import pandas as pd
from dash import Input, Output

from app import app

DATA_PATH = "datas/avocado.csv"

df = pd.read_csv(DATA_PATH)

COLUMNS_TO_HIDE = [
    "Unnamed: 0",
    "4046",
    "4225",
    "4770",
    "Small Bags",
    "Large Bags",
    "XLarge Bags",
]

VISIBLE_COLUMNS = [col for col in df.columns if col not in COLUMNS_TO_HIDE]


@app.callback(
    Output("page2-table", "data"),
    Output("page2-badge-count", "children"),
    Input("page2-select-region", "value"),
    Input("page2-radio-type", "value"),
)
def update_page2_table(selected_region, selected_type):
    dff = df.copy()

    if selected_region:
        dff = dff[dff["region"] == selected_region]

    if selected_type and selected_type != "Tous":
        dff = dff[dff["type"] == selected_type]

    return dff[VISIBLE_COLUMNS].to_dict("records"), f"Lignes: {len(dff)}"