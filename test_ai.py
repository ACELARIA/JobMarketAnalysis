from src.ai_services import AIService

ai = AIService()

print("Testing connection...\n")

response = ai.ask("Reply with exactly one word: Hello")

print("AI Response:")
print(response)