from moviepy import *

def create_tiktok_style_video(image_path, audio_path, caption_text, output_path, duration=15):
    try:
        # Load image
        img_clip = ImageClip(image_path).set_duration(duration)
        
        # Add Ken Burns effect (zoom + pan)
        img_clip = img_clip.resize(lambda t: 1 + 0.02*t)  # Slow zoom
        
        # Add caption text with TikTok style
        txt_clip = (TextClip(caption_text, 
                             fontsize=40, 
                             color='white',
                             stroke_color='black',
                             stroke_width=2,
                             font='Impact',
                             method='caption',
                             size=(600, None))
                    .set_position(('center', 'bottom'))
                    .set_duration(duration)
                    .crossfadein(0.5))
        
        # Load audio chunk
        audio = AudioFileClip(audio_path).subclip(0, min(duration, AudioFileClip(audio_path).duration))
        
        # Composite
        video = CompositeVideoClip([img_clip, txt_clip]).set_audio(audio)
        
        # Make it vertical (9:16 for TikTok)
        video = video.cropped(width=1080, height=1920, 
                             x_center=video.w/2, y_center=video.h/2)
        
        video.write_videofile(output_path, codec='libx264', audio_codec='aac')
        return output_path
    except Exception as e:
        print(f"Error creating video: {e}")
        return None