from services.agent_service import AgentService


agent = AgentService()


result = agent.run_agent(

    "youtube",

    "Create a YouTube video idea about the Bible"

)


print(result)
