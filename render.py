import os
os.environ.setdefault("PATH", "")

import sys
import m

from PyQt6.QtWidgets import QApplication, QWidget

m.echo("Before QApplication")

app = QApplication(sys.argv)

m.echo("After QApplication")

window = QWidget()

m.echo("Window created")

window.show()

m.echo("Window shown")

app.exec()