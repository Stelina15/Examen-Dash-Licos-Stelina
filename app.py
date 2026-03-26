from dash import Dash
import dash_bootstrap_components as dbc

from pages.page3 import layout as page3_layout

app = Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])
server = app.server
app.layout = page3_layout