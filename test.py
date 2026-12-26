import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv(override=True)

api_key = os.getenv("GROQ_API_KEY", "").strip()

print("API Key Loaded:", bool(api_key))
print("Key starts with gsk_:", api_key.startswith("gsk_"))
print("Key length:", len(api_key))

client = Groq(api_key=api_key)

res = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[{"role": "user", "content": "Say hello"}],
)

print(res.choices[0].message.content)