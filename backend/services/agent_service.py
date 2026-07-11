from config.agent_profiles import AGENT_PROFILES
from ai.router import AIRouter


class AgentService:

    def __init__(self):
        self.router = AIRouter()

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

        response = self.router.generate_text(
            prompt,
            task_type=task_type
        )

        return {
            "agent": agent_name,
            "task_type": task_type,
            "response": response
        }
