from memory.memory_store import MemoryStore


class MemoryManager:

    def __init__(self):
        self.store = MemoryStore()

    def remember(
        self,
        agent,
        information
    ):
        self.store.save({
            "agent": agent,
            "information": information
        })

    def recall(
        self,
        agent
    ):
        memories = self.store.load()
        return [
            item
            for item in memories
            if item["agent"] == agent
        ]
