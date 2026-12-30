import pandas as pd
import pyvista as pv
from sqlalchemy import create_engine

grid = pv.read("data/cfd_data.vti")
df = pd.DataFrame({
    "height": grid.points[:, 2],
    "velocity": grid["velocity"],
    "pressure": grid["pressure"],
})
profile = df.groupby("height", as_index=False).mean()

engine = create_engine("sqlite:///data/cfd.db")
profile.to_sql("profile", engine, if_exists="replace", index=False)
print(profile.head())