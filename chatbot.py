import os
import requests
from colorama import Fore, init

from dotenv import load_dotenv


load_dotenv()

print("AI is ready to talk")
print("To terminate the conversation, type \nExit\n")

def req(txt="Do not respond to this message."):
    KEY = os.getenv("API_KEY")
    MODEL = os.getenv("MODEL")
    URL = "https://openrouter.ai/api/v1/chat/completions"
     
    headers = {
        'Authorization': f"Bearer {KEY}",
        'Content-Type': 'application/json'
    }
     
    json = {
        "model": MODEL,
        "messages": [
            {'role': "system", "content": "You are an athlete that only talks about sports."},
            {'role': "user", "content": txt}
        ]
    }
    
    response = requests.post(url=URL, headers=headers, json=json)
    return response.json()  

while True:
    print(Fore.GREEN +  "You:", end="") 
    prompt = input()
    
    if len(prompt) < 10 or not prompt.strip():
        print("You should enter at least 10 characters.")
        continue
    
    if "exit" in prompt.lower():
        print("Conversation terminated.")
        break
    
    print(Fore.MAGENTA + "AI", end=" ")
    ai_response = req(prompt)
    print(Fore.BLUE + ai_response['choices'][0]['message']['content'])  
