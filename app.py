from dash import Dash
import dash_bootstrap_components as dbc

from pages.page2 import layout as page2_layout

app = Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])
server = app.server
app.layout = page2_layout

import pages.page2_cb