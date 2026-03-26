from dash import Dash, html, dcc, Output, Input
import dash_bootstrap_components as dbc

from pages.page1 import layout as page1_layout
from pages.page2 import layout as page2_layout
from pages.page3 import layout as page3_layout

app = Dash(
    __name__,
    external_stylesheets=[dbc.themes.BOOTSTRAP],
    suppress_callback_exceptions=True
)
server = app.server

navbar = dbc.NavbarSimple(
    brand="Application des M1 MECEN",
    brand_href="/",
    color="info",
    dark=True,
    className="mb-4",
    children=[
        dbc.NavItem(dbc.NavLink("Comparaison entre région", href="/page1")),
        dbc.NavItem(dbc.NavLink("Affichage des données", href="/page2")),
        dbc.NavItem(dbc.NavLink("Aide en ligne", href="/page3")),
    ],
)

app.layout = html.Div([
    dcc.Location(id="url"),
    navbar,
    html.Div(id="page-content"),
])

@app.callback(
    Output("page-content", "children"),
    Input("url", "pathname")
)
def display_page(pathname):
    if pathname == "/page2":
        return page2_layout
    elif pathname == "/page3":
        return page3_layout
    else:
        return page1_layout

import pages.page1_cb
import pages.page2_cb