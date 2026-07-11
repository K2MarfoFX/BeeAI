from services.orchestrator import Orchestrator


class CEOService:


	def __init__(self):

		self.orchestrator = Orchestrator()



	def execute(self, request):


		decision = self.orchestrator.choose_agent(
			request
		)


		if not decision:

			return {

				"status": "error",

				"message":
				"CEO could not determine the correct agent"

			}



		result = self.orchestrator.execute(
			request
		)


		return {

			"ceo_decision": decision,

			"result": result

		}

