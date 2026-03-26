from dash import Dash, html
import dash_bootstrap_components as dbc
from pages.page1 import layout as page1_layout

app = Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])
server = app.server

app.layout = page1_layout

import pages.page1_cb