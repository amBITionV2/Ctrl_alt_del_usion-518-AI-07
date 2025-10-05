import os
from pydub import AudioSegment
from pydub.silence import detect_silence
import tempfile

class AudioChunker:
    def __init__(self, output_folder='processed_audio'):
        self.output_dir = output_folder
        os.makedirs(self.output_dir, exist_ok=True)
    
    def chunk_audio(self, audio_path, chunk_duration_ms=15000, overlap_ms=2000):
        """
        Chunk audio file into smaller segments with precise control over chunk count
        
        Args:
            audio_path: Path to input audio file
            chunk_duration_ms: Duration of each chunk in milliseconds (default 15 seconds)
            overlap_ms: Overlap between chunks in milliseconds
        
        Returns:
            List of paths to chunk files
        """
        try:
            # Load audio
            audio = AudioSegment.from_file(audio_path)
            total_duration = len(audio)
            
            # Calculate target number of chunks based on chunk_duration_ms
            target_chunks = max(1, int(total_duration / chunk_duration_ms))
            
            # For demo purposes, cap at 15 chunks max as requested by user
            if target_chunks > 15:
                target_chunks = 15
                chunk_duration_ms = int(total_duration / target_chunks)
            
            print(f"Creating {target_chunks} chunks of ~{chunk_duration_ms/1000:.1f}s each")
            
            chunk_paths = []
            
            # Simple fixed-duration chunking to ensure exact count
            for i in range(target_chunks):
                start_ms = i * chunk_duration_ms
                end_ms = min(start_ms + chunk_duration_ms, total_duration)
                
                # Skip if chunk would be too small
                if end_ms - start_ms < 1000:  # Less than 1 second
                    break
                
                # Extract chunk
                chunk = audio[start_ms:end_ms]
                
                # Save chunk
                chunk_filename = f"chunk_{i:03d}.mp3"
                chunk_path = os.path.join(self.output_dir, chunk_filename)
                chunk.export(chunk_path, format="mp3", bitrate="128k")
                chunk_paths.append(chunk_path)
            
            print(f"Successfully created {len(chunk_paths)} chunks")
            return chunk_paths
        
        except Exception as e:
            print(f"Error chunking audio: {e}")
            # Fallback: simple fixed-duration chunks
            return self._simple_chunk(audio_path, chunk_duration_ms)
    
    def _simple_chunk(self, audio_path, chunk_duration_ms):
        """Fallback: Simple fixed-duration chunking"""
        try:
            audio = AudioSegment.from_file(audio_path)
            chunks = []
            
            for i in range(0, len(audio), chunk_duration_ms):
                chunk = audio[i:i+chunk_duration_ms]
                chunk_path = os.path.join(self.output_dir, f"chunk_{len(chunks):03d}.mp3")
                chunk.export(chunk_path, format="mp3")
                chunks.append(chunk_path)
            
            return chunks
        except:
            # Ultimate fallback: return original
            return [audio_path]