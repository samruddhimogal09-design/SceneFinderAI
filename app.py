from flask import Flask, render_template, request, jsonify
import os
import cv2
import requests

from google import genai
from PIL import Image
from config import GEMINI_API_KEY, OMDB_API_KEY

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    # Save Video
    video = request.files["video"]

    video_path = os.path.join(
        UPLOAD_FOLDER,
        "uploaded_video.mp4"
    )

    video.save(video_path)

    # Extract Frames
    cap = cv2.VideoCapture(video_path)

    count = 0

    while True:

        success, frame = cap.read()

        if not success:
            break

        if count % 60 == 0:

            cv2.imwrite(
                f"uploads/frame_{count}.jpg",
                frame
            )

        count += 1

    cap.release()

    # Load Frames
    images = [

        Image.open("uploads/frame_0.jpg"),

        Image.open("uploads/frame_360.jpg"),

        Image.open("uploads/frame_720.jpg")

    ]

    # Gemini
    client = genai.Client(
        api_key=GEMINI_API_KEY
    )

    response = client.models.generate_content(

    model="gemini-3.1-flash-lite",

    contents=[
            """
        Identify the movie.

        Return only:

        Title: movie name
        Year: release year

        Example:

        Title: When Harry Met Sally...
        Year: 1989
        """
    ] + images

)
    result = response.text.strip()

    print(result)
    lines = result.split("\n")

    movie_name = lines[0].replace("Title:", "").strip()

    movie_year = lines[1].replace("Year:", "").strip()

    print("Movie:", movie_name)

    print("Year:", movie_year)

    url = f"http://www.omdbapi.com/?t={movie_name}&y={movie_year}&type=movie&apikey={OMDB_API_KEY}"

    print("URL:", url)

    movie_data = requests.get(url).json()

    print("OMDB Response:", movie_data)

    return jsonify({

    "title": movie_data.get("Title", "Unknown"),

    "rating": movie_data.get("imdbRating", "N/A"),

    "genre": movie_data.get("Genre", "N/A"),

    "year": movie_data.get("Year", "N/A"),

    "poster": movie_data.get("Poster", ""),

    "plot": movie_data.get("Plot", "")

})


if __name__ == "__main__":
    app.run(debug=True)