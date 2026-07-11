from services.orchestrator import Orchestrator

brain = Orchestrator()

result = brain.execute(
    "Create a YouTube video script about Enoch"
)

print(result)
