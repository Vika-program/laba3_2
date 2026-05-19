from typing import Iterable, Iterator
from src.task import Task


class MyIterator(Iterator):
    def __init__(self, tasks: list[Task]):
        """Инициализация"""
        self._tasks = tasks
        self.index = 0

    def __iter__(self) -> Iterator[Task]:
        return self

    def __next__(self) -> Task:
        """
        Функция выдаёт следующий элемент коллекции
        :return: task
        """
        if self.index >= len(self._tasks):
            raise StopIteration("List index out of range")
        item = self._tasks[self.index]
        self.index += 1
        return item
