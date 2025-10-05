import streamlit as st
import requests
import time

st.set_page_config(
    page_title="MindSync Lite",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# API endpoints
API_BASE = "http://127.0.0.1:5002"

def upload_file(file):
    try:
        files = {"audio": file}
        response = requests.post(f"{API_BASE}/upload_audio", files=files, timeout=300)
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"Upload failed: {response.text}")
            return None
    except Exception as e:
        st.error(f"Upload error: {e}")
        return None

# --- UI Components ---

def main_content():
    st.title("🧠 MindSync Lite")
    st.subheader("Transform Lectures into Viral Learning")
    
    uploaded_file = st.file_uploader("Upload Your Lecture (Audio or Video)", type=['mp3', 'wav', 'm4a', 'ogg', 'mp4', 'mov', 'avi'])
    
    if uploaded_file is not None:
        st.session_state.uploaded_filename = uploaded_file.name
        if st.button("🚀 Generate Content", key="generate"):
            with st.spinner("🔥 Creating viral content..."):
                upload_result = upload_file(uploaded_file)
                
                if upload_result:
                    st.session_state.reels_data = upload_result.get('reels', [])
                    st.session_state.ranked_videos = upload_result.get('ranked_videos', [])
                    st.success("✅ Content generated!")
                    st.balloons()
                    st.rerun()
                else:
                    st.error("❌ Failed to generate content.")

    if 'reels_data' in st.session_state and st.session_state.reels_data:
        st.markdown("--- ")
        st.markdown("## 🔥 Your Viral Educational Content")
        if 'uploaded_filename' in st.session_state:
            st.markdown(f'<a href="{API_BASE}/download_notes/{st.session_state.uploaded_filename}" class="btn btn-success">Download Notes</a>', unsafe_allow_html=True)
        
        for reel in st.session_state.reels_data:
            display_feed_card(reel)

    if 'ranked_videos' in st.session_state and st.session_state.ranked_videos:
        st.markdown("--- ")
        st.markdown("## 📚 Top YouTube Lectures")
        display_ranked_videos(st.session_state.ranked_videos)

def display_feed_card(reel):
    st.markdown(f"### 🎬 Chunk {reel.get('chunk_index', 0) + 1}")
    st.markdown(f"**📝 Summary:** {reel.get('summary', '')}")
    
    audio_url = f"{API_BASE}/get_audio/{reel.get('chunk_index', 0)}"
    st.audio(audio_url, format="audio/mp3")
    


    memes = reel.get('memes', [])
    if memes:
        for meme in memes:
            st.image(f"{API_BASE}{meme.get('image_path', '')}", width=300)
            st.markdown(f"**😎 Gen Z:** {meme.get('gen_z_caption', '')}")
            st.markdown(f"**🔥 Roast:** {meme.get('roast_caption', '')}")

def display_ranked_videos(videos):
    for video in videos:
        st.markdown(f"<a href='{video['link']}' target='_blank'><img src='{video['thumbnail']}' width='100%'></a>", unsafe_allow_html=True)
        st.markdown(f"##### [{video['title']}]({video['link']})")
        st.markdown(f"**Channel:** {video['channelName']}")
        st.markdown(f"**Popularity Score:** {video['popularityScore']:,}")
        st.markdown("--- ")

# --- App Execution ---
main_content()
