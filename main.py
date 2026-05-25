import tkinter as tk
from tkinter import messagebox
from utils.task import Task
from utils.file_handler import FileHandler

class TaskManager:
    def __init__(self, root):
        self.root = root
        self.tasks = []
        self.file_handler = FileHandler()

        self.create_widgets()
        self.load_tasks()

    def create_widgets(self):
        # Создаем элементы интерфейса
        self.task_entry = tk.Entry(self.root, width=40)
        self.task_entry.pack(pady=10)

        self.add_button = tk.Button(self.root, text="Добавить задачу", command=self.add_task)
        self.add_button.pack(pady=5)

        self.task_list = tk.Listbox(self.root, width=50)
        self.task_list.pack(pady=20)

    def add_task(self):
        task_text = self.task_entry.get()
        if task_text:
            new_task = Task(task_text)
            self.tasks.append(new_task)
            self.task_list.insert(tk.END, task_text)
            self.task_entry.delete(0, tk.END)
            self.save_tasks()

    def load_tasks(self):
        tasks_data = self.file_handler.load_data()
        if tasks_data:
            for task in tasks_data:
                self.tasks.append(Task(task['text'], task['priority'], task['completed']))
                self.task_list.insert(tk.END, task['text'])

    def save_tasks(self):
        tasks_data = [task.to_dict() for task in self.tasks]
        self.file_handler.save_data(tasks_data)

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Менеджер задач")
    app = TaskManager(root)
    root.mainloop()
