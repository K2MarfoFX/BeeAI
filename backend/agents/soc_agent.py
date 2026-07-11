from services.agent_service import AgentService


agent_service = AgentService()



def soc(task):

    response = agent_service.run_agent(

        "soc",

        task

    )


    return response
