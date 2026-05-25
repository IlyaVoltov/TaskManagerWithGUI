import json

class FileHandler:
    def __init__(self):
        self.file_name = 'tasks.json'

    def save_data(self, data):
        with open(self.file_name, 'w') as f:
            json.dump(data, f)

    def load_data(self):
        try:
            with open(self.file_name, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return []
