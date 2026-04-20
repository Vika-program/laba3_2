from src.task_queue import TaskQueue
from src.task import Task


def main() -> None:
    """
    Обязательнная составляющая программ, которые сдаются. Является точкой входа в приложение
    :return: Данная функция ничего не возвращает
    """
    t1 = Task(1, 'apple', 2)
    t1.set_status('ready')
    t1.set_status('running')
    t2 = Task(2, 'orange', 4)
    t3 = Task(3, 'banana', 2)
    t3.set_status('ready')
    t4 = Task(4, 'pineapple', 3)
    t5 = Task(5, 'grapefruit', 5)
    t5.set_status('ready')
    t5.set_status('running')
    print("Создаём коллецию")
    tasks = TaskQueue()
    print("Добавляем задачи")
    tasks.add(t1)
    tasks.add(t2)
    tasks.add(t3)
    tasks.add(t4)
    tasks.add(t5)
    print("Задачи с приоритетом > 1")
    for task in tasks.filter_by_priority(lambda priority: priority > 1):
        print(task)
    print("Задачи с приоритетом = 3")
    for task in tasks.filter_by_priority(lambda priority: priority == 3):
        print(task)
    print("Задачи со статусом running")
    for task in tasks.filter_by_status('running'):
        print(task)

if __name__ == "__main__":
    main()
