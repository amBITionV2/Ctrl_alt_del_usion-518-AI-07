import os
import json
import sys
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from werkzeug.utils import secure_filename
import tempfile
import random
import logging

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Create necessary directories
UPLOAD_FOLDER = '/tmp/temp_uploads'
PROCESSED_FOLDER = '/tmp/processed_audio'
GENERATED_FOLDER = '/tmp/generated_memes'

# Ensure directories exist
for folder in [UPLOAD_FOLDER, PROCESSED_FOLDER, GENERATED_FOLDER]:
    os.makedirs(folder, exist_ok=True)

# Sample educational memes data
def generate_sample_educational_reels():
    """Generate sample educational reels using our educational memes"""
    educational_memes = [
        {
            "id": "edu_1",
            "caption": "Understanding Python functions vs implementing them",
            "template": "comparison",
            "gen_z_caption": "POV: Learning programming and actually getting it 🧠",
            "roast_caption": "Your programming understanding went from 0 to 0.1 💀",
            "image_path": "https://via.placeholder.com/800x600/4F46E5/FFFFFF?text=Educational+Meme+1",
            "votes": 0
        },
        {
            "id": "edu_2", 
            "caption": "Before vs after understanding algorithms",
            "template": "comparison",
            "gen_z_caption": "That moment when the algorithm finally clicks ✨",
            "roast_caption": "Still confused but with more confidence 💀",
            "image_path": "https://via.placeholder.com/800x600/7C3AED/FFFFFF?text=Educational+Meme+2",
            "votes": 0
        },
        {
            "id": "edu_3",
            "caption": "Data structures: theory vs practice", 
            "template": "comparison",
            "gen_z_caption": "POV: You thought you understood linked lists 😅",
            "roast_caption": "Your code is held together by hopes and prayers 💀",
            "image_path": "https://via.placeholder.com/800x600/059669/FFFFFF?text=Educational+Meme+3",
            "votes": 0
        },
        {
            "id": "edu_4",
            "caption": "Machine learning: expectations vs reality",
            "template": "comparison", 
            "gen_z_caption": "AI will solve everything! (narrator: it didn't) 🤖",
            "roast_caption": "Your model has 99% accuracy on the training data only 💀",
            "image_path": "https://via.placeholder.com/800x600/DC2626/FFFFFF?text=Educational+Meme+4",
            "votes": 0
        },
        {
            "id": "edu_5",
            "caption": "Understanding databases: theory vs queries",
            "template": "comparison",
            "gen_z_caption": "SELECT * FROM understanding WHERE clarity = 'high' 📊",
            "roast_caption": "Your JOIN statements are more confused than you are 💀", 
            "image_path": "https://via.placeholder.com/800x600/7C2D12/FFFFFF?text=Educational+Meme+5",
            "votes": 0
        }
    ]
    
    results = []
    for i, meme in enumerate(educational_memes):
        results.append({
            "chunk": i + 1,
            "transcript": f"Educational content for {meme['caption']}",
            "summary": f"Key concepts: {meme['caption']}",
            "memes": [meme]
        })
    
    return results

@app.route('/')
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "message": "MindSync Lite API is running"})

@app.route('/get_reels', methods=['GET'])
def get_reels():
    """Get educational meme reels"""
    try:
        reels = generate_sample_educational_reels()
        return jsonify(reels)
    except Exception as e:
        app.logger.error(f"Error getting reels: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/upload_audio', methods=['POST'])
def upload_audio():
    """Handle audio file upload and processing"""
    try:
        if 'audio' not in request.files:
            return jsonify({"error": "No file provided"}), 400
        
        file = request.files['audio']
        if file.filename == '':
            return jsonify({"error": "No file selected"}), 400
        
        # For demo purposes, return educational sample data
        reels = generate_sample_educational_reels()
        return jsonify(reels)
        
    except Exception as e:
        app.logger.error(f"Error processing audio: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/vote_meme', methods=['POST'])
def vote_meme():
    """Handle meme voting"""
    try:
        data = request.get_json()
        meme_id = data.get('meme_id')
        vote_type = data.get('vote_type')
        
        return jsonify({"message": f"Vote {vote_type} recorded for meme {meme_id}"})
    except Exception as e:
        app.logger.error(f"Error voting on meme: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/social', methods=['GET'])
def get_social_feed():
    """Get social media feed"""
    try:
        demo_posts = [
            {
                "content": "Just generated my first educational meme! This app is amazing! 🤯",
                "author": "Student1",
                "created_at": "2025-10-02 11:30:00"
            },
            {
                "content": "Finally understand algorithms thanks to these visual memes 📚",
                "author": "CodeLearner",
                "created_at": "2025-10-02 10:15:00"
            },
            {
                "content": "Who knew learning could be this fun? 🚀",
                "author": "TechStudent",
                "created_at": "2025-10-02 09:45:00"
            }
        ]
        return jsonify(demo_posts)
    except Exception as e:
        app.logger.error(f"Error getting social feed: {e}")
        return jsonify({"error": str(e)}), 500

# Vercel serverless function handler
def handler(request):
    """Vercel serverless function handler"""
    return app(request.environ, lambda status, headers: None)

if __name__ == '__main__':
    # For local development
    app.run(debug=True, host='0.0.0.0', port=8080)