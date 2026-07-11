from config.agent_profiles import AGENT_PROFILES
from ai.router import AIRouter
from memory.memory_manager import MemoryManager


class AgentService:

    def __init__(self):
        self.router = AIRouter()
        self.memory = MemoryManager()

    def run_agent(
        self,
        agent_name,
        prompt
    ):

        if agent_name not in AGENT_PROFILES:
            return {
                "status": "error",
                "message":
                f"Unknown agent: {agent_name}"
            }

        profile = AGENT_PROFILES[agent_name]
        task_type = profile["task_type"]

        previous_memory = self.memory.recall(
            agent_name
        )

        enhanced_prompt = f"""
Agent:
{agent_name}

Previous knowledge:
{previous_memory}

New task:
{prompt}

Use previous knowledge when helpful.

"""

        response = self.router.generate_text(
            enhanced_prompt,
            task_type=task_type
        )

        self.memory.remember(
            agent_name,
            response
        )

        return {
            "agent": agent_name,
            "task_type": task_type,
            "memory_used": previous_memory,
            "response": response
        }
