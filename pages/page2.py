from dash import dash_table
import dash_bootstrap_components as dbc
import pandas as pd

DATA_PATH = "datas/avocado.csv"

df = pd.read_csv(DATA_PATH)

regions = sorted(df["region"].dropna().unique())
types_avocat = sorted(df["type"].dropna().unique())

COLUMNS_TO_HIDE = [
    "Unnamed: 0",
    "4046",
    "4225",
    "4770",
    "Small Bags",
    "Large Bags",
    "XLarge Bags",
]

visible_columns = [col for col in df.columns if col not in COLUMNS_TO_HIDE]

layout = dbc.Container(
    [
        dbc.Card(
            [
                dbc.CardHeader(
                    "Affichage des données",
                    className="bg-info text-white fw-bold"
                ),
                dbc.CardBody(
                    [
                        dbc.Row(
                            [
                                dbc.Col(
                                    [
                                        dbc.Label("Sélectionner une région :", className="text-white"),
                                        dbc.Select(
                                            id="page2-select-region",
                                            options=[
                                                {"label": region, "value": region}
                                                for region in regions
                                            ],
                                            value="Albany" if "Albany" in regions else regions[0],
                                        ),
                                    ],
                                    xs=12,
                                    lg=5,
                                ),
                                dbc.Col(
                                    [
                                        dbc.Label("Sélectionner un type :", className="text-white"),
                                        dbc.RadioItems(
                                            id="page2-radio-type",
                                            options=[
                                                {"label": "Tous", "value": "Tous"},
                                                *[
                                                    {"label": t, "value": t}
                                                    for t in types_avocat
                                                ],
                                            ],
                                            value="Tous",
                                            inline=True,
                                            className="text-white",
                                        ),
                                    ],
                                    xs=12,
                                    lg=5,
                                ),
                                dbc.Col(
                                    [
                                        dbc.Badge(
                                            "Lignes: 0",
                                            id="page2-badge-count",
                                            color="primary",
                                            className="mt-4"
                                        )
                                    ],
                                    xs=12,
                                    lg=2,
                                    className="d-flex align-items-start justify-content-lg-end",
                                ),
                            ],
                            className="bg-dark p-3 rounded mb-3 g-3"
                        ),
                        dash_table.DataTable(
                            id="page2-table",
                            columns=[
                                {"name": col, "id": col}
                                for col in visible_columns
                            ],
                            data=df[visible_columns].head(10).to_dict("records"),
                            sort_action="native",
                            page_size=10,
                            style_table={"overflowX": "auto"},
                            style_cell={"textAlign": "left"},
                            style_header={
                                "backgroundColor": "#f8f9fa",
                                "fontWeight": "bold"
                            },
                        ),
                    ]
                ),
            ],
            className="shadow"
        )
    ],
    fluid=True,
    className="py-3"
)