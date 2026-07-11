from agents.youtube_agent import youtube
from agents.trading_agent import trading
from agents.memory_agent import memory


class CEOAgent:

    def __init__(self):
        self.name = "BeeAI CEO Agent"


    def remember(self, key, value):

        return memory.save_memory(
            key,
            value
        )


    def analyze_request(self, request):

        request = request.lower()


        if "youtube" in request or "video" in request:

            topic = (
                request
                .replace("youtube", "")
                .replace("video", "")
            )

            return youtube.create_content_plan(topic)


        elif (
            "trade" in request
            or "market" in request
            or "forex" in request
            or "eurusd" in request
            or "gbpjpy" in request
        ):

            symbol = "UNKNOWN"

            if "eurusd" in request:
                symbol = "EURUSD"

            elif "gbpjpy" in request:
                symbol = "GBPJPY"


            return trading.analyze_market(
                symbol,
                "H1"
            )


        else:

            return {
                "message": "I need more information."
            }


ceo = CEOAgent()
