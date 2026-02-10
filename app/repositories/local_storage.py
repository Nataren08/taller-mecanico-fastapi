import json, os
class JSONRepository:
    def __init__(self, name):
        self.path = f'app/data/{name}.json'
        if not os.path.exists('app/data'): os.makedirs('app/data')
        if not os.path.exists(self.path): 
            with open(self.path, 'w') as f: json.dump([], f)
    def read(self):
        with open(self.path, 'r') as f: return json.load(f)
    def write(self, data):
        with open(self.path, 'w') as f: json.dump(data, f, indent=4)
    def save(self, item):
        data = self.read()
        data.append(item)
        self.write(data)