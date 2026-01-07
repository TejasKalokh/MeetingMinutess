import whisper
import torch
import os
from typing import Dict, List
from models.schemas import TranscriptSegment


class TranscriptionService:
    """Service for converting audio to text using OpenAI Whisper"""
    
    def __init__(self, model_name: str = "base"):
        """
        Initialize the transcription service
        
        Args:
            model_name: Whisper model size (tiny, base, small, medium, large)
        """
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"Loading Whisper model '{model_name}' on {self.device}...")
        self.model = whisper.load_model(model_name, device=self.device)
        print("Whisper model loaded successfully!")
    
    def transcribe_audio(self, audio_path: str) -> Dict:
        """
        Transcribe audio file to text
        
        Args:
            audio_path: Path to the audio file
            
        Returns:
            Dictionary containing transcript and segments
        """
        if not os.path.exists(audio_path):
            raise FileNotFoundError(f"Audio file not found: {audio_path}")
        
        print(f"Transcribing audio file: {audio_path}")
        
        # Transcribe with word-level timestamps
        result = self.model.transcribe(
            audio_path,
            task="transcribe",
            language=None,  # Auto-detect language
            verbose=False,
            word_timestamps=True
        )
        
        # Extract segments with timestamps
        segments = []
        for i, segment in enumerate(result.get("segments", [])):
            segments.append(TranscriptSegment(
                speaker=f"Speaker {(i % 3) + 1}",  # Placeholder, will be updated by diarization
                start_time=segment["start"],
                end_time=segment["end"],
                text=segment["text"].strip()
            ))
        
        transcript_data = {
            "transcript": result["text"],
            "segments": segments,
            "language": result.get("language", "unknown"),
            "duration": segments[-1].end_time if segments else 0.0
        }
        
        print(f"Transcription complete. Language: {transcript_data['language']}, Duration: {transcript_data['duration']:.2f}s")
        
        return transcript_data
    
    def format_transcript(self, segments: List[TranscriptSegment]) -> str:
        """
        Format transcript segments into readable text
        
        Args:
            segments: List of transcript segments
            
        Returns:
            Formatted transcript string
        """
        formatted = []
        for segment in segments:
            time_str = self._format_timestamp(segment.start_time)
            formatted.append(f"[{time_str}] {segment.speaker}: {segment.text}")
        
        return "\n".join(formatted)
    
    @staticmethod
    def _format_timestamp(seconds: float) -> str:
        """Convert seconds to MM:SS format"""
        minutes = int(seconds // 60)
        secs = int(seconds % 60)
        return f"{minutes:02d}:{secs:02d}"
