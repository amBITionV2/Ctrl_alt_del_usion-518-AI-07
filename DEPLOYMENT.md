# MindSync Lite - Deployment Guide

## Overview
MindSync Lite is deployed using a hybrid approach:
- **Backend API**: Deployed on Vercel (serverless functions)
- **Frontend**: Deployed on Streamlit Cloud

## Quick Start

### 1. Deploy Backend to Vercel

1. Push your code to GitHub
2. Connect your GitHub repo to Vercel
3. Vercel will automatically detect the `vercel.json` configuration
4. Set environment variables in Vercel dashboard:
   - `GOOGLE_API_KEY`: Your Google API key for AI services

### 2. Deploy Frontend to Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Connect your GitHub repository
3. Set the main file path: `frontend/streamlit_app.py`
4. The app will automatically deploy

## Environment Variables

### Backend (Vercel)
- `GOOGLE_API_KEY`: Required for AI-powered meme generation

### Frontend (Streamlit Cloud)
- Update the API base URL in `streamlit_app.py` to point to your deployed Vercel backend

## Architecture

```
User Browser
    ↓
Streamlit Cloud (Frontend)
    ↓ API calls
Vercel (Backend API)
    ↓ AI calls
Google Gemini API
```

## Features Deployed

✅ **Educational Meme Generation**: AI-powered memes based on lecture content
✅ **Modern UI**: TikTok/Instagram-style dark mode interface  
✅ **Audio Processing**: Upload and process lecture audio
✅ **Social Features**: Voting and feed functionality
✅ **Mobile Responsive**: Works on all devices

## URLs

After deployment:
- **Frontend**: `https://your-app.streamlit.app`
- **Backend API**: `https://your-project.vercel.app`

## Testing

Test the deployment with these endpoints:
- `GET /` - Health check
- `GET /get_reels` - Get educational memes
- `POST /upload_audio` - Upload lecture audio
- `GET /social` - Get social feed

## Support

For issues with deployment, check:
1. Vercel deployment logs
2. Streamlit Cloud logs  
3. Environment variables are set correctly