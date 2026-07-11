from agents.memory_agent import memory

save = memory.save_memory(
    "youtube_channel",
    "Christian history documentaries"
)

print(save)

retrieve = memory.get_memory(
    "youtube_channel"
)

print(retrieve)
