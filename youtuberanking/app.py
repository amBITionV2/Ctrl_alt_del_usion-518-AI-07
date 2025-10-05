# app.py
# A simple Flask backend to rank YouTube videos by a calculated popularity score.

import logging
import json
from flask import Flask, request, jsonify, render_template
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from config import Config

# --- Configuration ---
app = Flask(__name__)
app.config.from_object(Config)

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# --- Helper Function for Popularity Calculation ---
def calculate_popularity(stats):
    """
    Calculates a popularity score for a video based on its stats.
    The formula can be adjusted to prioritize different metrics.
    This example uses a weighted sum of views and likes.
    Note: Comments can also be a good metric, but they are sometimes disabled.
    Likes can also be hidden, so we need to handle that.
    """
    view_count = int(stats.get('viewCount', 0))
    like_count = int(stats.get('likeCount', 0))
    comment_count = int(stats.get('commentCount', 0))

    # --- Popularity Score Formula ---
    # Weight views more heavily as they represent overall reach,
    # and likes as a strong indicator of positive engagement.
    score = (view_count * 0.5) + (like_count * 0.3) + (comment_count * 0.2)
    return score


def _get_ranked_videos(topic):
    """
    Internal function to search for videos on a topic and return the top 3,
    ranked by a popularity score.
    """
    # 1. Validate API Key
    api_key = app.config.get("API_KEY")
    if not api_key or api_key == "YOUR_YOUTUBE_API_KEY_HERE":
        logging.error("YouTube API key is not configured.")
        return (
            jsonify({"error": "Server configuration error: API key is missing."}),
            500,
        )

    try:
        # 2. Initialize YouTube API client
        youtube = build(
            app.config["YOUTUBE_API_SERVICE_NAME"],
            app.config["YOUTUBE_API_VERSION"],
            developerKey=api_key,
        )

        # 3. Search for videos by topic to get their IDs
        # We fetch more than 3 (e.g., 25) to have a good pool for ranking.
        search_response = youtube.search().list(
            q=topic,
            type="video",
            part="snippet",
            maxResults=25,
            videoDefinition="high",  # Optional: filter for HD videos
        ).execute()

        video_ids = [
            item["id"]["videoId"] for item in search_response.get("items", [])
        ]

        if not video_ids:
            return jsonify({"message": "No videos found for this topic."}), 404

        # 4. Get detailed video statistics for each video ID
        video_response = youtube.videos().list(
            id=",".join(video_ids), part="snippet,statistics"
        ).execute()

        videos_with_stats = []
        for item in video_response.get("items", []):
            # 5. Calculate popularity score for each video
            stats = item.get("statistics", {})
            score = calculate_popularity(stats)

            # 6. Format the video data
            video_data = {
                "id": item["id"],
                "title": item["snippet"]["title"],
                "link": f"https://www.youtube.com/watch?v={item['id']}",
                "thumbnail": item["snippet"]["thumbnails"]["high"]["url"],
                "channelName": item["snippet"]["channelTitle"],
                "stats": {
                    "views": int(stats.get("viewCount", 0)),
                    "likes": int(stats.get("likeCount", 0)),
                    "comments": int(stats.get("commentCount", 0)),
                },
                "popularityScore": score,
            }
            videos_with_stats.append(video_data)

        # 7. Sort videos by the popularity score in descending order
        ranked_videos = sorted(
            videos_with_stats, key=lambda x: x["popularityScore"], reverse=True
        )

        # 8. Return the top 3 videos with the topic
        return jsonify({"topic": topic, "videos": ranked_videos[:3]})

    except HttpError as e:
        # Handle API-specific errors (e.g., invalid key, quota exceeded)
        error_content = json.loads(e.content.decode('utf-8'))
        error_details = error_content.get("error", {}).get("errors", [{}])[0]
        logging.error(
            f'YouTube API HttpError: {e.resp.status} {e.reason} - {error_details.get("reason", "Unknown")}: {error_details.get("message", "No message")}'
        )
        return (
            jsonify(
                {
                    "error": "An error occurred with the YouTube API.",
                    "reason": error_details.get("reason", "Unknown"),
                }
            ),
            e.resp.status,
        )
    except Exception as e:
        # Handle other unexpected errors
        logging.error(f"An unexpected server error occurred: {e}", exc_info=True)
        return jsonify({"error": "An unexpected server error occurred."}), 500


# --- Health Check / Index Route ---
@app.route("/")
def index():
    """Renders the simple HTML frontend for the demo."""
    return render_template("index.html")


# --- API Endpoints ---
@app.route("/rank_videos", methods=["POST"])
def rank_videos():
    """
    API endpoint to search for videos on a topic and return the top 3,
    ranked by a popularity score.
    """
    data = request.get_json()
    if not data or "topic" not in data:
        return jsonify({"error": "Missing 'topic' in request body"}), 400

    topic = data["topic"]
    return _get_ranked_videos(topic)


@app.route("/rank_videos_from_lecture", methods=["POST"])
def rank_videos_from_lecture():
    """
    API endpoint that uses a hardcoded lecture topic to find and rank related videos.
    """
    lecture_topic = "Calculus"
    return _get_ranked_videos(lecture_topic)


# --- Main execution ---
if __name__ == "__main__":
    # The development server is run on http://127.0.0.1:5000 by default
    # For production, use a WSGI server like Gunicorn:
    # gunicorn --bind 0.0.0.0:8000 app:app
    app.run(debug=True, port=5000)