import os

import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, dcc, html

# 1. Obtenemos la ruta dinámica de la carpeta donde está este archivo app.py
#BASE_DIR = os.path.dirname(os.path.abspath(__file__))
#ruta = os.path.join(BASE_DIR, "afluencia.csv")

# 2. Leemos el archivo CSV con pandas para tener la tabla de datos
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "afluencia.csv")

metrobus = pd.read_csv(CSV_PATH, encoding="utf-8")
metrobus["fecha"] = pd.to_datetime(metrobus["fecha"], errors="coerce")
metrobus["afluencia"] = pd.to_numeric(metrobus["afluencia"], errors="coerce")

lineas = sorted(metrobus["linea"].dropna().unique())
linea_inicial = lineas[0] if lineas else None

# 3. Creamos la gráfica (ajustando X e Y según los nombres exactos de tus columnas)
fig = px.line(
    metrobus.loc[metrobus["linea"] == linea_inicial].copy().sort_values("fecha"),
    x="fecha",
    y="afluencia",
    labels={"fecha": "Fecha", "afluencia": "Afluencia"},
    title=f"Afluencia: {linea_inicial}",
)

app = Dash(__name__)
server = app.server

app.layout = html.Div([
    html.H1("afluencia vs Líneas del metrobus"),
    dcc.Dropdown(options=lineas, value=linea_inicial, clearable=False, id="menu_linea"),
    dcc.Graph(id="grafica", figure=fig),
])

# El callback: cuando cambie el valor del menú, vuelve a dibujar la gráfica
@app.callback(
    Output("grafica", "figure"),          # lo que se actualiza
    Input("menu_linea", "value"),      # lo que la persona mueve
)
def actualizar(linea_seleccionada):                 # recibe el valor del menú
    datos = metrobus.loc[metrobus["linea"] == linea_seleccionada].copy()
    datos = datos.dropna(subset=["fecha", "afluencia"])
    datos = datos.sort_values("fecha")

    return px.line(
        datos,
        x="fecha",
        y="afluencia",
        labels={"fecha": "Fecha", "afluencia": "Afluencia"},
        title=f"Afluencia: {linea_seleccionada}",
    )

if __name__ == "__main__":
    app.run(debug=True)