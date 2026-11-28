import os
from dotenv import load_dotenv
from openai import OpenAI
 
load_dotenv()
key = os.environ.get("AZURE_OPENAI_API_KEY")
print(f"AZURE_OPENAI_API_KEY: {key}")
endpoint = os.environ.get("ENDPOINT_URL")
print(f"ENDPOINT_URL: {endpoint}")
deployment = os.environ.get("DEPLOYMENT_NAME")
print(f"DEPLOYMENT_NAME: {deployment}")
PROMPT = "The three primary colors are red, blue, and"
 
 
def ask_model(prompt):
    client = OpenAI(
        base_url=os.environ["ENDPOINT_URL"],
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    response = client.chat.completions.create(
        model=os.environ["DEPLOYMENT_NAME"],
        messages=[
            {"role": "system", "content": "Continue the user's text from exactly where it stops."},
            {"role": "user", "content": prompt},
        ],
        max_completion_tokens=50
        
    )
    return response.choices[0].message.content
 
 
reply = ask_model(PROMPT)
print(PROMPT + reply)
