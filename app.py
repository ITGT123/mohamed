from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "AIzaSyBeUUPGxuSed5jCSVlLtncgE2Cmnq-uwr8"

@app.route("/")
def home():
    return render_template("index.html", videos=None, selected_video=None)

@app.route("/search")
def search():
    query = request.args.get("query")
    url = "https://www.googleapis.com/youtube/v3/search"

    params = {
        "part": "snippet",
        "q": query,
        "key": API_KEY,
        "maxResults": 8,
        "type": "video"
    }

    response = requests.get(url, params=params)
    data = response.json()

    videos = []
    for item in data.get("items", []):
        videos.append({
            "title": item["snippet"]["title"],
            "thumbnail": item["snippet"]["thumbnails"]["medium"]["url"],
            "videoId": item["id"]["videoId"]
        })

    selected_video = request.args.get("video")

    return render_template("index.html", videos=videos, selected_video=selected_video)

if __name__ == "__main__":
    app.run(debug=True)
