from pathlib import Path

from dash import dcc
import dash_bootstrap_components as dbc

DATA_DIR = Path("datas")


def read_markdown(filename: str) -> str:
    file_path = DATA_DIR / filename
    return file_path.read_text(encoding="utf-8")


content_expli1 = read_markdown("expli1.md")
content_expli2 = read_markdown("expli2.md")
content_expli3 = read_markdown("expli3.md")

layout = dbc.Container(
    [
        dbc.Card(
            [
                dbc.CardHeader(
                    "PRÉSENTATION DE DASH",
                    className="bg-info text-white fw-bold"
                ),
                dbc.CardBody(
                    [
                        dbc.Tabs(
                            [
                                dbc.Tab(
                                    dcc.Markdown(content_expli1, className="p-3"),
                                    label="Accueil",
                                ),
                                dbc.Tab(
                                    dcc.Markdown(content_expli2, className="p-3"),
                                    label="Layout",
                                ),
                                dbc.Tab(
                                    dcc.Markdown(content_expli3, className="p-3"),
                                    label="Callback",
                                ),
                            ]
                        )
                    ],
                    className="bg-dark text-white"
                ),
            ],
            className="shadow"
        )
    ],
    fluid=True,
    className="py-3"
)