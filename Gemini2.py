from google import genai
from dotenv import load_dotenv
import os

load_dotenv(encoding="utf-8-sig")

client=genai.Client(api_key=os.getenv('GEMINI_API_KEY'))

chat = client.chats.create(model="gemini-3.6-flash")


while True:
    message=input("> ")
    if message == "exit":
        break

    res = chat.send_message(message)
    print(res.text)