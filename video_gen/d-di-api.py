# https://github.com/didi/DDID-API-Python
# pip install requests gtts
import requests
import base64
from gtts import gTTS

# Step 1: Create realistic child voice
text = "Hi Daddy! I love you so much! Today I want to tell you... you are my superhero!"
tts = gTTS(text=text, lang='en', slow=True)
tts.save("child_voice.mp3")
print("✅ Voice created!")

# Step 2: Upload to D-ID
API_KEY = "YOUR_FREE_DID_KEY"  # from studio.d-id.com

# Upload image
with open("son_photo.jpg", "rb") as f:
    img_response = requests.post(
        "https://api.d-id.com/images",
        headers={"Authorization": f"Basic {API_KEY}"},
        files={"image": f}
    )
image_url = img_response.json()["url"]
print("✅ Image uploaded!")

# Upload audio
with open("child_voice.mp3", "rb") as f:
    audio_response = requests.post(
        "https://api.d-id.com/audios",
        headers={"Authorization": f"Basic {API_KEY}"},
        files={"audio": f}
    )
audio_url = audio_response.json()["url"]
print("✅ Audio uploaded!")

# Step 3: Create talking video
talk = requests.post(
    "https://api.d-id.com/talks",
    headers={
        "Authorization": f"Basic {API_KEY}",
        "Content-Type": "application/json"
    },
    json={
        "source_url": image_url,
        "script": {
            "type": "audio",
            "audio_url": audio_url
        },
        "config": {
            "stitch": True,        # keeps full image (not just face)
            "fluent": True,        # smoother motion
            "pad_audio": 0.0
        }
    }
)

talk_id = talk.json()["id"]
print(f"✅ Video generating... ID: {talk_id}")

# Step 4: Download video
import time
time.sleep(10)  # wait for processing

result = requests.get(
    f"https://api.d-id.com/talks/{talk_id}",
    headers={"Authorization": f"Basic {API_KEY}"}
)

video_url = result.json()["result_url"]
video = requests.get(video_url)
with open("son_talking.mp4", "wb") as f:
    f.write(video.content)

print("🎉 Done! Watch: son_talking.mp4")