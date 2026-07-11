class YouTubeAgent:

    def __init__(self):
        self.name = "BeeAI YouTube Agent"

    def create_content_plan(self, topic):
        return {
            "agent": self.name,
            "topic": topic,
            "ideas": [
                "Create a powerful introduction hook",
                "Write a structured video script",
                "Generate SEO title options",
                "Create thumbnail concepts"
            ]
        }


youtube = YouTubeAgent()
