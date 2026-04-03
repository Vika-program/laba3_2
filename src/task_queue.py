from src.task import Task
from typing import Callable, Iterable

class TaskQueue:
    def __init__(self):
        """инициализация"""
        self._tasks = []

    def add(self, task: Task):
        """
        Добавляем задачу
        :param task
        :return: None
        """
        self._tasks.append(task)

    def __iter__(self) -> Iterable[Task]:
        """
        Функция, благодаря которой поддерживается итерация по коллекции
        :return: генератор
        """
        return (task for task in self._tasks)

    def filter_by_status(self, status: str) -> Iterable[Task]:
        """
        Фильтруем задачи по статусу
        :param status: статус задачи
        :return: возвращает итерируемый объект из задач
        """
        return (task for task in self if task.status == status)

    def filter_by_priority(self, func: Callable[[int], bool]) -> Iterable[Task]:
        """
        Фильтруем задачи по приоритету
        :param func: функция, которая будет фильтровать задачи по приоритету (передаю функцию,
        чтобы мы могли использовать разные условия (>, >=, ==))
        :return: возвращает итерируемый объект из задач
        """
        return (task for task in self if func(task.priority))
