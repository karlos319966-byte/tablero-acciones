import os
import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html

# 1. Obtenemos la ruta dinámica de la carpeta donde está este archivo app.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ruta = os.path.join(BASE_DIR, "afluencia.csv")

# 2. Leemos el archivo CSV con pandas para tener la tabla de datos
metrobus = pd.read_csv(ruta)

# 3. Creamos la gráfica (ajustando X e Y según los nombres exactos de tus columnas)
fig = px.line(metrobus, x="linea", y=["afluencia"])

app = Dash(__name__)
server = app.server

app.layout = html.Div([
    html.H1("afluencia vs Líneas del metrobus"),
    dcc.Dropdown(options=list(lineas.keys()), value="Linea 1", clearable=False, id="menu_linea"),
    dcc.Graph(id="grafica"),
])

# El callback: cuando cambie el valor del menú, vuelve a dibujar la gráfica
@app.callback(
    Output("grafica", "figure"),          # lo que se actualiza
    Input("menu_linea", "value"),      # lo que la persona mueve
)
def actualizar(linea):                 # recibe el valor del menú
    return px.bar(x=linea, y=["afluencia"],
                  labels={"x": "linea", "y": "afluencia"}, title=f"Lineas {linea}")

if __name__ == "__main__":
    app.run(debug=True)