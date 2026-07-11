from memory.memory_manager import MemoryManager


memory = MemoryManager()


memory.remember(
    "youtube",
    "Bible mystery videos perform well"
)


result = memory.recall(
    "youtube"
)


print(result)
