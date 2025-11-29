from typing import TYPE_CHECKING

from PySide6 import QtCore, QtGui

from sindel.config import RESOURCE_PATH, SCALE


if TYPE_CHECKING:
    from sindel.widgets import Sindel


class AnimationController(QtCore.QObject):
    def __init__(self, parent: Sindel, speed: int = 10):
        super().__init__(parent)
        self.widget = parent
        self.setIdleAnimation()

    def setRunningAnimation(self, flipped=False):
        movie = QtGui.QMovie(
            f"{RESOURCE_PATH}/animations/running-l.gif"
            if flipped
            else f"{RESOURCE_PATH}/animations/running-r.gif"
        )
        self.widget.label.setMovie(movie)
        movie.start()

    def setIdleAnimation(self):
        pixmap = QtGui.QPixmap(f"{RESOURCE_PATH}/animations/idle.png")
        scaled = pixmap.scaled(
            pixmap.width() * SCALE,
            pixmap.height() * SCALE,
            mode=QtGui.Qt.TransformationMode.FastTransformation,
        )
        self.widget.label.setPixmap(scaled)
        self.widget.resize(scaled.size())

    def setDieAnimation(self):
        movie = QtGui.QMovie(f"{RESOURCE_PATH}/animations/die.gif")
        self.widget.label.setMovie(movie)
        movie.start()
