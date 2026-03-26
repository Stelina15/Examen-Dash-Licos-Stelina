from dash import html, dcc
import dash_bootstrap_components as dbc

layout = dbc.Container([

    dbc.Card([

        # 🔵 HEADER
        dbc.CardHeader(
            html.H4("Quantités vendues (Total Volume)", className="text-center")
        ),

        # 🔵 BODY
        dbc.CardBody([

            dbc.Row([

                # 🟢 COLONNE GAUCHE → GRAPHIQUE GLOBAL
                dbc.Col([
                    dcc.Graph(
                        id="graph-total"
                    )
                ], width=6),

                # 🟣 COLONNE DROITE → SELECT + GRAPH
                dbc.Col([

                    dbc.Badge(
                        "Sélectionnez une région :",
                        color="primary",
                        className="mb-2"
                    ),

                    dbc.Select(
                        id="select-region",
                        options=[
                            {"label": "Albany", "value": "Albany"},
                            {"label": "Boston", "value": "Boston"},
                            {"label": "Chicago", "value": "Chicago"}
                        ],
                        value="Albany",
                        className="mb-3"
                    ),

                    dcc.Graph(
                        id="graph-region"
                    )

                ], width=6)

            ])

        ])

    ])

], fluid=True)