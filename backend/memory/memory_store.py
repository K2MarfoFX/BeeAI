import json
import os

MEMORY_FILE = "memory_data.json"

class MemoryStore:

    def __init__(self):
        if not os.path.exists(MEMORY_FILE):
            with open(
                MEMORY_FILE,
                "w"
            ) as file:
                json.dump(
                    [],
                    file
                )

    def save(self, data):
        memories = self.load()
        memories.append(data)

        with open(
            MEMORY_FILE,
            "w"
        ) as file:
            json.dump(
                memories,
                file,
                indent=4
            )

    def load(self):
        with open(
            MEMORY_FILE,
            "r"
        ) as file:
            return json.load(file)
