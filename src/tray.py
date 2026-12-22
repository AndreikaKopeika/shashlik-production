"""Учёт выдачи с одного блюда в пределах процесса."""

from threading import Lock


class Tray:
    def __init__(self, pieces: int):
        if type(pieces) is not int or pieces < 0:
            raise ValueError("Запас должен быть целым и неотрицательным.")
        self._remaining = pieces
        self._lock = Lock()

    @property
    def remaining(self) -> int:
        with self._lock:
            return self._remaining

    def take(self, pieces: int = 1) -> bool:
        """Выдать всю порцию или оставить запас без изменений."""
        if type(pieces) is not int or pieces < 1:
            raise ValueError("Порция должна быть целым положительным числом.")
        with self._lock:
            if pieces > self._remaining:
                return False
            self._remaining -= pieces
            return True
