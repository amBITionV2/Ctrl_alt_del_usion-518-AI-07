from pydub import AudioSegment

def mix_audio(audio1_path, audio2_path, output_path, overlay_start=0, gain=-10):
    try:
        audio1 = AudioSegment.from_file(audio1_path)
        audio2 = AudioSegment.from_file(audio2_path)

        # Reduce volume of the first audio
        audio1 = audio1 + gain

        # Overlay the second audio on the first one
        mixed_audio = audio1.overlay(audio2, position=overlay_start)

        mixed_audio.export(output_path, format="mp3")
        return output_path
    except Exception as e:
        print(f"Error mixing audio: {e}")
        return None
