from google import genai
from PIL import Image
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

image = Image.open("uploads/test.jpg")

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=[
        "Identify this movie or series scene. If unsure, provide the most likely answer.",
        image
    ]
)

print(response.text)