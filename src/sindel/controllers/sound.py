from typing import TYPE_CHECKING

from PySide6 import QtCore, QtMultimedia

from sindel.config import RESOURCE_PATH


if TYPE_CHECKING:
    from sindel.widgets import Sindel


class SoundController(QtCore.QObject):
    def __init__(self, parent: Sindel):
        super().__init__(parent)

        self.output = QtMultimedia.QAudioOutput()
        self.player = QtMultimedia.QMediaPlayer()
        self.player.setAudioOutput(self.output)

        self.sounds = {
            "running": f"{RESOURCE_PATH}/sounds/running.mp3",
            "birth": f"{RESOURCE_PATH}/sounds/birth.mp3",
            "die": f"{RESOURCE_PATH}/sounds/die.mp3",
            "duplicate": f"{RESOURCE_PATH}/sounds/duplicate.mp3",
        }

    def _play(self, key):
        path = self.sounds.get(key)
        if not path:
            return

        self.player.stop()
        self.player.setSource(QtCore.QUrl.fromLocalFile(path))
        self.player.play()

    def playRunning(self):
        self.player.setLoops(10)
        self._play("running")

    def playBirth(self):
        self.player.setLoops(1)
        self._play("birth")

    def playDie(self):
        self.player.setLoops(1)
        self._play("die")

    def playDuplicate(self):
        self.player.setLoops(1)
        self._play("duplicate")
