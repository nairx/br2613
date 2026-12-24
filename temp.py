from google import genai
import os
api_key = os.getenv("gemini_api_key")
client=genai.Client(api_key=api_key)
chat=client.chats.create(model="gemini-2.5-flash")
response = chat.send_message("provide 5 python mcq in json format")
print(response.text)


