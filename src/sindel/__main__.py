import os
import sys

from PySide6 import QtWidgets

from sindel.widgets import Sindel


if __name__ == "__main__":
    os.environ["QT_QPA_PLATFORM"] = "xcb"
    os.environ["QT_FFMPEG_LOGGING_LEVEL"] = "quiet"
    app = QtWidgets.QApplication([])

    widget = Sindel()
    widget.show()
    widget.moveController.center()

    sys.exit(app.exec())
