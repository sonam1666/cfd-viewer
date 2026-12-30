import pandas as pd
import plotly.express as px
from fastapi import FastAPI
from fastapi.responses import FileResponse, HTMLResponse
from sqlalchemy import create_engine

app = FastAPI(title="CFD API")
engine = create_engine("sqlite:///data/cfd.db")


@app.get("/profile")
def profile():
    return pd.read_sql("SELECT * FROM profile", engine).to_dict(orient="records")


@app.get("/model")
def model():
    return FileResponse("data/cfd_data.vti")


@app.get("/chart", response_class=HTMLResponse)
def chart():
    df = pd.read_sql("SELECT * FROM profile", engine)
    return px.line(df, x="velocity", y="height", title="Velocity by height").to_html()