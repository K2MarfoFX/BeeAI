from services.ceo_service import CEOService

ceo = CEOService()
response = ceo.execute("Create a YouTube video script about Enoch")
print(response)
