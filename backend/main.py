from fastapi import FastAPI
from api.routes import router


app = FastAPI(
	title="BeeAI",
	description="AI Command Center",
	version="0.1.0"
)


app.include_router(router)


@app.get("/")
def home():
	return {
		"message": "Welcome to BeeAI!",
		"status": "online"
	}

