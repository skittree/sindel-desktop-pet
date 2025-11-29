from PySide6 import QtGui, QtWidgets
from PySide6.QtCore import QPoint, QTimer

from sindel.config import MAX_SINDEL_COUNT
from sindel.controllers import AnimationController, MoveController, SoundController


SINDEL_COUNT = 0


class Sindel(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        global SINDEL_COUNT
        SINDEL_COUNT += 1

        self.setupDecorations()

        self.dying = False
        self.label = QtWidgets.QLabel(self, scaledContents=True)
        self.transform = QtGui.QTransform()
        self.mainLayout = QtWidgets.QVBoxLayout(self)
        self.mainLayout.addWidget(self.label)

        self.animationController = AnimationController(self)
        self.moveController = MoveController(self)
        self.soundController = SoundController(self)

        self.moveController.stoppedMoving.connect(
            self.animationController.setIdleAnimation
        )
        self.moveController.startedMoving.connect(
            self.animationController.setRunningAnimation
        )
        self.moveController.startedMoving.connect(self.soundController.playRunning)
        self.moveController.stoppedMoving.connect(self.soundController.player.stop)
        self.moveController.stoppedMoving.connect(self.duplicate)
        self.moveController.randomWalkTimer.start()

        self.soundController.playBirth()

    def setupDecorations(self):
        self.setWindowFlags(
            QtGui.Qt.WindowType.FramelessWindowHint
            | QtGui.Qt.WindowType.WindowStaysOnTopHint
            | QtGui.Qt.WindowType.Tool
        )
        self.setAttribute(QtGui.Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setStyleSheet("background: transparent;")

    def duplicate(self):
        def initChild(parent):
            if (
                SINDEL_COUNT >= MAX_SINDEL_COUNT
                or self.dying
                or self.moveController.stepTimer.isActive()
            ):
                return
            child = Sindel(self)
            child.move(self.pos() + QPoint(100, 0))
            child.show()
            self.soundController.playDuplicate()

        QTimer.singleShot(1000, lambda: initChild(self))

    def mousePressEvent(self, event):
        if not self.dying:
            global SINDEL_COUNT
            SINDEL_COUNT -= 1
            self.dying = True
            self.animationController.setDieAnimation()
            self.soundController.playDie()
            self.moveController.stop()
            QTimer.singleShot(600, self.close)
            if SINDEL_COUNT == 0:
                QTimer.singleShot(2000, QtWidgets.QApplication.quit)
