import numpy as np
import pyvista as pv

grid = pv.ImageData(dimensions=(61, 41, 21), spacing=(0.5, 0.5, 2), origin=(-15, -10, 0))
x, y, z = grid.points.T

velocity = 10 + 0.1 * z - 8 * np.exp(-np.sqrt(x**2 + y**2) / 3)
grid["velocity"] = velocity
grid["pressure"] = 0.6125 * (15**2 - velocity**2)

grid.save("data/cfd_data.vti")
print("Saved", grid.n_points, "points")