YouTube Video Ranking API
# YouTube Video Ranking API

This is a simple Flask backend server that exposes a single API endpoint to find and rank the top 3 most popular YouTube videos for a given topic.

## 1. Prerequisites

*   Python 3.8+
*   pip and virtualenv

## 2. Local Development Setup

It's recommended to use a virtual environment to manage project dependencies.

# For macOS/Linux
python3 -m venv venv
source venv/bin/activate

# For Windows
python -m venv venv
.\venv\Scripts\activate

### Install Dependencies
Install all the required Python packages using the requirements.txt file.

```bash
pip install -r requirements.txt
```

### Configure Your API Key
You need a YouTube Data API v3 key from the Google Cloud Console.

1.  Create a copy of the example environment file:
    ```bash
    cp .env.example .env
    ```
2.  Open the newly created `.env` file.
3.  Replace `"YOUR_YOUTUBE_API_KEY_HERE"` with your actual API key.

### Run the Development Server
Start the Flask development server.

```bash
flask run
```

The server will start, typically on `http://127.0.0.1:5000`.

## 3. How to Call the API

You can use any API client like Postman or a command-line tool like curl to test the endpoint.

Endpoint: POST /rank_videos

Example using curl
Open a new terminal and run the following command to search for videos about "learning python":

```bash
curl -X POST http://127.0.0.1:5000/rank_videos \
  -H 'Content-Type: application/json' \
  -d '{"topic": "learning python"}'
```

Example Response
If successful, you will receive a JSON array containing the top 3 videos, similar to this:

```json
[
    {
        "channelName": "Programming with Mosh",
        "id": "kqtD5dpn9C8",
        "link": "https://www.youtube.com/watch?v=kqtD5dpn9C8",
        "popularityScore": 12345678.9,
        "stats": {
            "comments": 15000,
            "likes": 350000,
            "views": 25000000
        },
        "thumbnail": "https://i.ytimg.com/vi/kqtD5dpn9C8/hqdefault.jpg",
        "title": "Python for Beginners - Full Course"
    },
    {
        "channelName": "freeCodeCamp.org",
        "id": "_uQrJ0TkZlc",
        "link": "https://www.youtube.com/watch?v=_uQrJ0TkZlc",
        "popularityScore": 9876543.2,
        "stats": {
            "comments": 22000,
            "likes": 480000,
            "views": 20000000
        },
        "thumbnail": "https://i.ytimg.com/vi/_uQrJ0TkZlc/hqdefault.jpg",
        "title": "Learn Python - Full Course for Beginners [Tutorial]"
    },
    {
        "channelName": "CS Dojo",
        "id": "Z1Yd7upQsXY",
        "link": "https://www.youtube.com/watch?v=Z1Yd7upQsXY",
        "popularityScore": 5432109.8,
        "stats": {
            "comments": 9000,
            "likes": 180000,
            "views": 8500000
        },
        "thumbnail": "https://i.ytimg.com/vi/Z1Yd7upQsXY/hqdefault.jpg",
        "title": "Python Tutorial for Absolute Beginners #1 - What Are Variables?"
    }
]
```

## 4. Production Deployment

For production, do not use the built-in Flask development server. Instead, use a production-grade WSGI server like Gunicorn.

```bash
# Install Gunicorn
pip install gunicorn

# Run the app with 4 worker processes, binding to port 8000
gunicorn --workers 4 --bind 0.0.0.0:8000 app:app
```
