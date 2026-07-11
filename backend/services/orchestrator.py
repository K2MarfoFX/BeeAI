from agents.youtube_agent import youtube
from agents.trading_agent import trading
from agents.soc_agent import soc


class Orchestrator:


    def __init__(self):

        self.agents = {

            "youtube": youtube,

            "trading": trading,

            "soc": soc

        }



    def choose_agent(self, task):

        task_lower = task.lower()



        if any(
            word in task_lower
            for word in [
                "youtube",
                "video",
                "script",
                "thumbnail",
                "title",
                "channel",
                "content"
            ]
        ):

            return "youtube"



        if any(
            word in task_lower
            for word in [
                "trade",
                "market",
                "forex",
                "stock",
                "crypto"
            ]
        ):

            return "trading"



        if any(
            word in task_lower
            for word in [
                "security",
                "hack",
                "soc",
                "vulnerability",
                "incident"
            ]
        ):

            return "soc"



        return None



    def execute(self, task):


        agent_name = self.choose_agent(task)



        if not agent_name:

            return {

                "status": "error",

                "message": "No suitable agent found"

            }



        agent = self.agents[agent_name]



        # YouTube Agent

        if agent_name == "youtube":

            result = agent.create_content_plan(
                task
            )



        # Trading Agent

        elif agent_name == "trading":

            if hasattr(agent, "analyze"):

                result = agent.analyze(
                    task
                )

            else:

                result = {

                    "status": "error",

                    "message":
                    "Trading agent method not found"

                }



        # SOC Agent

        elif agent_name == "soc":

            if callable(agent):

                result = agent(
                    task
                )

            elif hasattr(agent, "analyze"):

                result = agent.analyze(
                    task
                )

            else:

                result = {

                    "status": "error",

                    "message":
                    "SOC agent method not found"

                }



        return {

            "agent": agent_name,

            "result": result

        }
