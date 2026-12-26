from dotenv import load_dotenv

import anthropic
load_dotenv()

client = anthropic.Anthropic()
message = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=1024,
    messages=[{"role": "user","content":"Explain what an AI Agent is one short sentence."}
    ],
)

for block in message.content:
    if block.type == "text":
        print(block.text)