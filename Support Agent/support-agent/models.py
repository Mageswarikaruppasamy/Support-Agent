import os
from google import genai
from dotenv import load_dotenv

load_dotenv(".env.local")

client = genai.Client(
    api_key=os.getenv("GENAI_API_KEY")
)

models = client.models.list()

for m in client.models.list():
    print("NAME:", m.name)
    print("FIELDS:", m)
    print("-" * 50)