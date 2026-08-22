from google import genai
from dotenv import load_dotenv
import os

load_dotenv(encoding="utf-8-sig")

client=genai.Client(api_key=os.getenv('GEMINI_API_KEY'))

chat = client.chats.create(model="gemini-3.6-flash")

response =client.models.generate_content_stream(
    model="gemini-3.6-flash",
    contents='Why is the moon look white?'
)

for stream in response:
    print(stream.text)


