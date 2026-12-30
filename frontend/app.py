import os
os.environ["QT_API"] = "pyqt6"

import sys
import tempfile

import pyvista as pv
import requests
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from PyQt6.QtWidgets import (
    QApplication, QComboBox, QHBoxLayout, QMainWindow, QMessageBox, QVBoxLayout, QWidget
)
from pyvistaqt import QtInteractor

API = "http://127.0.0.1:8000"


class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("CFD Application")
        self.resize(1100, 650)

        self.profile = requests.get(f"{API}/profile", timeout=10).json()

        path = os.path.join(tempfile.gettempdir(), "cfd_model.vti")
        with open(path, "wb") as file:
            file.write(requests.get(f"{API}/model", timeout=30).content)
        self.grid = pv.read(path)

        self.field = QComboBox()
        self.field.addItems(["velocity", "pressure"])
        self.view = QtInteractor(self)
        self.figure = Figure()
        self.canvas = FigureCanvasQTAgg(self.figure)

        middle = QHBoxLayout()
        middle.addWidget(self.view, 2)
        middle.addWidget(self.canvas, 1)
        layout = QVBoxLayout()
        layout.addWidget(self.field)
        layout.addLayout(middle, 1)
        page = QWidget()
        page.setLayout(layout)
        self.setCentralWidget(page)

        self.field.currentTextChanged.connect(self.draw)
        self.draw(self.field.currentText())

    def draw(self, field):
        self.view.clear()
        self.view.add_mesh(self.grid.slice_orthogonal(), scalars=field, cmap="turbo")
        self.view.add_axes()

        self.figure.clear()
        ax = self.figure.add_subplot()
        ax.plot([row[field] for row in self.profile], [row["height"] for row in self.profile])
        ax.set_xlabel(f"Average {field}")
        ax.set_ylabel("Height (m)")
        self.figure.tight_layout()
        self.canvas.draw()

    def closeEvent(self, event):
        self.view.close()
        super().closeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    try:
        window = Window()
    except requests.RequestException:
        QMessageBox.critical(None, "CFD Application", "Cannot reach the API. Start it first.")
        sys.exit(1)
    window.show()
    sys.exit(app.exec())