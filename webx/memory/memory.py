from datetime import datetime


class Memory:

    def __init__(self):

        self.data = {}

        self.timeline = []

    def set(self, key, value):

        self.data[key] = value

        self.timeline.append({
            "time": datetime.now(),
            "action": "SET",
            "key": key,
            "value": value
        })

    def get(self, key, default=None):

        return self.data.get(key, default)

    def exists(self, key):

        return key in self.data

    def append(self, key, value):

        if key not in self.data:

            self.data[key] = []

        self.data[key].append(value)

        self.timeline.append({
            "time": datetime.now(),
            "action": "APPEND",
            "key": key,
            "value": value
        })

    def all(self):

        return self.data

    def history(self):

        return self.timeline