
import os
from dotenv import load_dotenv
import anthropic

load_dotenv()

client = anthropic.Anthropic()

try:
    response = client.models.generate_content(
        model=os.getenv("ANTHROPIC_MODEL"),
        contents="Explain what an AI Agent is in one sentence."
    )

    print("Gemini response:", response.text)

except Exception as e:
    print("Error type:", type(e).__name__)
    print("Error details:", str(e))
