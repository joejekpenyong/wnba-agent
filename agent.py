from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

response = client.responses.create(
    model="gpt-6-luna",
    input=[{"role": "user", "content": "What was the Golden State Valkyries' WNBA record from May 8 to May 14, 2026?"}]
)

print(response.output_text)