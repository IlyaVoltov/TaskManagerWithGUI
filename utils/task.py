class Task:
    def __init__(self, text, priority=1, completed=False):
        self.text = text
        self.priority = priority
        self.completed = completed

    def to_dict(self):
        return {
            'text': self.text,
            'priority': self.priority,
            'completed': self.completed
        }
