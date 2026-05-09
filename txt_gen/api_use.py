import requests
from dotenv import load_dotenv
import os

load_dotenv()  # Load environment variables from .env file
token = os.getenv('token')  # Debug: Check if token is loaded
API_URL = "https://api-inference.huggingface.co/models/gpt2"
headers = {"Authorization": f"Bearer {token}"}

response = requests.post(API_URL, json={"inputs": "Hello world"}, headers=headers)
print(f"Status: {response.status_code}")
print(f"Response: {response.text}")
print(response.json())
