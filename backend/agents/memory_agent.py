class MemoryAgent:

    def __init__(self):
        self.name = "BeeAI Memory Agent"
        self.memory = {}


    def save_memory(self, key, value):

        self.memory[key] = value

        return {
            "status": "saved",
            "key": key,
            "value": value
        }


    def get_memory(self, key):

        if key in self.memory:

            return {
                "key": key,
                "value": self.memory[key]
            }

        return {
            "message": "No memory found."
        }


memory = MemoryAgent()
