# pip install requests Pillow

import requests
from PIL import Image
from io import BytesIO

API_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-2-1"
headers = {"Authorization": "Bearer YOUR_FREE_HF_TOKEN"}

def generate_image(prompt):
    response = requests.post(API_URL, json={"inputs": prompt})
    image = Image.open(BytesIO(response.content))
    image.save("output.png")
    image.show()

generate_image("a cat sitting on moon, realistic, 4k")


# prompt = "a cat sitting on moon, realistic, 4k"