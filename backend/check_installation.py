import sys
import numpy
import pandas
import vtk
import pyvista
import PyQt6
import fastapi
import sqlalchemy
import matplotlib
import plotly

print("Python:", sys.version)
print("NumPy:", numpy.__version__)
print("Pandas:", pandas.__version__)
print("VTK:", vtk.vtkVersion.GetVTKVersion())
print("PyVista:", pyvista.__version__)
print("FastAPI:", fastapi.__version__)
print("All core libraries imported successfully!")