from src.task import Task
from typing import Callable, Iterator
from src.iterator import MyIterator


class TaskQueue:
    def __init__(self):
        """Инициализация"""
        self._tasks = []

    def add(self, task: Task):
        """
        Добавляем задачу
        :param task
        :return: None
        """
        self._tasks.append(task)

    def __iter__(self) -> Iterator[Task]:
        """
        Функция, благодаря которой поддерживается итерация по коллекции
        :return: итератор
        """
        return MyIterator(self._tasks)

    def filter_by_status(self, status: str) -> Iterator[Task]:
        """
        Фильтруем задачи по статусу
        :param status: статус задачи
        :return: генератор
        """
        for task in self:
            if task.status == status:
                yield task

    def filter_by_priority(self, func: Callable[[int], bool]) -> Iterator[Task]:
        """
        Фильтруем задачи по приоритету
        :param func: функция, которая будет фильтровать задачи по приоритету (передаю функцию,
        чтобы мы могли использовать разные условия (>, >=, ==))
        :return: генератор
        """
        for task in self:
            if func(task.priority):
                yield task
