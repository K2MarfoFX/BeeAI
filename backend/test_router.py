from ai.router import AIRouter

router = AIRouter()

response = router.generate_text(
    "Say hello from BeeAI."
)

print(response)