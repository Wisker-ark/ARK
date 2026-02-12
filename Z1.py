"""Задача 1"""
class ToDoList:
    def __init__(self):
        self.tasks: List[str] = []
        pass
    def add_task(self, task: str) -> None:
        self.tasks.append(task)
        pass
    def remove_task(self, task: str) -> None:
        self.tasks.remove(task)
        pass
    def show_tasks(self) -> List[str]:
        return list(self.tasks)


todo = ToDoList()
todo.addTask("Сделать домашку")
todo.addTask("Купить хлеба")
print(todo.showTasks())
todo.removeTask("Купить хлеба")
print(todo.showTasks())



