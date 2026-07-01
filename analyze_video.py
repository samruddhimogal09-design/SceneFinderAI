from google import genai
from PIL import Image
from config import GEMINI_API_KEY

# Gemini Client
client = genai.Client(api_key=GEMINI_API_KEY)

# Load Frames
images = [

    Image.open("uploads/frame_0.jpg"),

    Image.open("uploads/frame_360.jpg"),

    Image.open("uploads/frame_720.jpg")

]

# Send to Gemini
response = client.models.generate_content(

    model="gemini-3.1-flash-lite",

    contents=[
        """
        Analyze these video frames carefully.

        Your task is to identify the movie or web series.

        Provide:

        1. Top 3 most likely movie or series names.
        2. Confidence percentage for each prediction.
        3. Main actors visible (if recognizable).
        4. Language.
        5. Reason for prediction.

        IMPORTANT:
        Do not give only one answer.
        Always provide exactly 3 possible matches ranked from most likely to least likely.

        Format:

        #1 Movie/Series Name - XX%

        #2 Movie/Series Name - XX%

        #3 Movie/Series Name - XX%

        Actors:
        ...

        Language:
        ...

        Reason:
        ...
        """
    ] + images

)

print(response.text)