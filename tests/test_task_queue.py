import pytest
from src.task import Task
from src.task_queue import TaskQueue

class TestTaskQueue:
    @pytest.fixture(autouse=True)
    def test_data(self):
        """Тестовые данные"""
        self.tasks = TaskQueue()
        task1 = Task(1, "Task 1", 2)
        task2 = Task(2, "Task 2", 1)
        task3 = Task(3, "Task 3", 4)
        task1.set_status("ready")
        task2.set_status("ready")
        task2.set_status("running")
        self.tasks.add(task1)
        self.tasks.add(task2)
        self.tasks.add(task3)

    def test_second_iteration(self, capsys):
        """Проверяем, что повторная итерация работает"""
        for task in self.tasks:
            print(task.description)
        captured = capsys.readouterr()
        assert 'Task 1' in captured.out
        assert 'Task 2' in captured.out
        assert 'Task 3' in captured.out
        for task in self.tasks:
            print(task.description)
        captured2 = capsys.readouterr()
        assert 'Task 1' in captured2.out
        assert 'Task 2' in captured2.out
        assert 'Task 3' in captured2.out

    def test_independence_iterators(self):
        """Проверяем, что итераторы не зависят друг от друга"""
        iter1 = iter(self.tasks)
        iter2 = iter(self.tasks)
        res1 = next(iter1)
        res2 = next(iter2)
        assert res1 is res2

    def test_filter_by_status(self, capsys):
        """Проверяем фильтр по статусу"""
        for task in self.tasks.filter_by_status("ready"):
            print(task.description)
        captured = capsys.readouterr()
        assert 'Task 1' in captured.out

    def test_filter_by_priority(self, capsys):
        """Проверяем фильтр по приоритету"""
        for task in self.tasks.filter_by_priority(lambda priority: priority > 1):
            print(task.description)
        captured = capsys.readouterr()
        assert 'Task 1' in captured.out
        assert 'Task 3' in captured.out
        for task in self.tasks.filter_by_priority(lambda priority: priority == 2):
            print(task.description)
        captured2 = capsys.readouterr()
        assert 'Task 1' in captured2.out

    def test_error(self):
        """Проверяем обработку StopIteration"""
        iter1 = iter(self.tasks)
        next(iter1)
        next(iter1)
        next(iter1)
        with pytest.raises(StopIteration):
            next(iter1)
