from dash import html, dcc
import dash_bootstrap_components as dbc
import pandas as pd

DATA_PATH = "datas/avocado.csv"

df = pd.read_csv(DATA_PATH)
regions = sorted(df["region"].dropna().unique())

layout = dbc.Container(
    [
        dbc.Card(
            [
                dbc.CardHeader(
                    html.H4(
                        "Quantités vendues (Total Volume)",
                        className="text-white mb-0"
                    ),
                    className="bg-info"
                ),
                dbc.CardBody(
                    [
                        dbc.Row(
                            [
                                dbc.Col(
                                    dcc.Graph(id="graph-total"),
                                    xs=12,
                                    lg=6
                                ),
                                dbc.Col(
                                    [
                                        dbc.Badge(
                                            "Sélectionnez une région :",
                                            color="primary",
                                            className="mb-2 w-100"
                                        ),
                                        dbc.Select(
                                            id="select-region",
                                            options=[
                                                {"label": region, "value": region}
                                                for region in regions
                                            ],
                                            value="Albany" if "Albany" in regions else regions[0],
                                            className="mb-3"
                                        ),
                                        dcc.Graph(id="graph-region"),
                                    ],
                                    xs=12,
                                    lg=6
                                ),
                            ],
                            className="g-3"
                        )
                    ]
                ),
            ],
            className="shadow"
        )
    ],
    fluid=True,
    className="py-3"
)