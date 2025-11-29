import math
import random
from typing import TYPE_CHECKING

from PySide6 import QtCore, QtWidgets

from sindel.config import SCALE


if TYPE_CHECKING:
    from sindel.widgets import Sindel


class MoveController(QtCore.QObject):
    stoppedMoving = QtCore.Signal()
    startedMoving = QtCore.Signal(bool)

    def __init__(self, parent: Sindel, speed=3):
        super().__init__(parent)
        self.widget = parent
        self.speed = speed * SCALE
        self.geometry = QtWidgets.QApplication.primaryScreen().geometry()

        self.currentPosition = self.widget.pos()
        self.targetPosition = QtCore.QPoint(0, 0)

        self.stepTimer = QtCore.QTimer()
        self.stepTimer.timeout.connect(self._step)

        self.randomWalkTimer = QtCore.QTimer(interval=2000)
        self.randomWalkTimer.timeout.connect(self.moveToRandomPosition)

    def center(self):
        targetX = (self.geometry.width() - self.widget.width()) // 2
        targetY = (self.geometry.height() - self.widget.height()) // 2
        self.widget.move(targetX, targetY)

    def moveToRandomPosition(self):
        self.randomWalkTimer.setInterval(random.randint(2000, 10000))
        screenRect = QtWidgets.QApplication.primaryScreen().geometry()
        x = random.randint(0, screenRect.width() - self.widget.width())
        y = random.randint(0, screenRect.height() - self.widget.height())

        self.currentPosition = self.widget.pos()
        self.targetPosition = QtCore.QPoint(x, y)
        dx = self.targetPosition.x() - self.currentPosition.x()
        self.startedMoving.emit(dx < 0)

        if not self.stepTimer.isActive():
            self.stepTimer.start(15)

    def _step(self):
        origin = self.currentPosition
        target = self.targetPosition

        dx = target.x() - origin.x()
        dy = target.y() - origin.y()

        distance = math.hypot(dx, dy)

        if distance <= self.speed:
            self.widget.move(target)
            self.stepTimer.stop()
            self.stoppedMoving.emit()
            return

        directionX = dx / distance
        directionY = dy / distance

        newX = origin.x() + directionX * self.speed
        newY = origin.y() + directionY * self.speed
        self.widget.move(int(newX), int(newY))

        self.currentPosition = self.widget.pos()

    def stop(self):
        self.randomWalkTimer.stop()
        self.stepTimer.stop()
