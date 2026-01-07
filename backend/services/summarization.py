from transformers import pipeline, AutoTokenizer, AutoModelForSeq2SeqLM
import torch
import re
from typing import List, Dict


class SummarizationService:
    """Service for generating meeting summaries using transformer models"""
    
    def __init__(self, model_name: str = "facebook/bart-large-cnn"):
        """
        Initialize the summarization service
        
        Args:
            model_name: HuggingFace model for summarization
        """
        self.device = 0 if torch.cuda.is_available() else -1
        print(f"Loading summarization model '{model_name}'...")
        
        try:
            self.summarizer = pipeline(
                "summarization",
                model=model_name,
                device=self.device
            )
            print("Summarization model loaded successfully!")
        except Exception as e:
            print(f"Error loading model, falling back to distilbart: {e}")
            # Fallback to smaller model
            self.summarizer = pipeline(
                "summarization",
                model="sshleifer/distilbart-cnn-12-6",
                device=self.device
            )
    
    def generate_summary(self, transcript: str, max_length: int = 250, min_length: int = 100) -> Dict:
        """
        Generate a comprehensive summary from transcript
        
        Args:
            transcript: Full meeting transcript
            max_length: Maximum summary length
            min_length: Minimum summary length
            
        Returns:
            Dictionary containing summary and extracted information
        """
        print("Generating summary...")
        
        # Clean transcript
        cleaned_transcript = self._clean_text(transcript)
        
        # Split long transcripts into chunks
        chunks = self._split_into_chunks(cleaned_transcript, max_chunk_size=1024)
        
        # Summarize each chunk
        summaries = []
        for chunk in chunks:
            try:
                result = self.summarizer(
                    chunk,
                    max_length=max_length,
                    min_length=min_length,
                    do_sample=False
                )
                summaries.append(result[0]['summary_text'])
            except Exception as e:
                print(f"Error summarizing chunk: {e}")
                summaries.append(chunk[:200] + "...")
        
        # Combine summaries
        combined_summary = " ".join(summaries)
        
        # Extract structured information
        key_points = self._extract_key_points(cleaned_transcript)
        action_items = self._extract_action_items(cleaned_transcript)
        decisions = self._extract_decisions(cleaned_transcript)
        participants = self._extract_participants(transcript)
        
        return {
            "summary": combined_summary,
            "key_points": key_points,
            "action_items": action_items,
            "decisions": decisions,
            "participants": participants
        }
    
    def _clean_text(self, text: str) -> str:
        """Remove timestamps and speaker labels for cleaner summarization"""
        # Remove timestamp patterns like [00:00]
        text = re.sub(r'\[\d{2}:\d{2}\]', '', text)
        # Remove speaker labels like "Speaker 1:"
        text = re.sub(r'Speaker \d+:', '', text)
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        return text
    
    def _split_into_chunks(self, text: str, max_chunk_size: int = 1024) -> List[str]:
        """Split text into manageable chunks for processing"""
        words = text.split()
        chunks = []
        current_chunk = []
        current_length = 0
        
        for word in words:
            current_length += len(word) + 1
            if current_length > max_chunk_size:
                chunks.append(" ".join(current_chunk))
                current_chunk = [word]
                current_length = len(word)
            else:
                current_chunk.append(word)
        
        if current_chunk:
            chunks.append(" ".join(current_chunk))
        
        return chunks
    
    def _extract_key_points(self, text: str) -> List[str]:
        """Extract key points from the transcript"""
        # Simple extraction based on sentence importance
        sentences = [s.strip() for s in text.split('.') if len(s.strip()) > 20]
        
        # Keywords that indicate important points
        important_keywords = ['important', 'key', 'critical', 'must', 'need to', 'should', 'will', 'decided']
        
        key_points = []
        for sentence in sentences[:10]:  # Limit to first 10 sentences
            if any(keyword in sentence.lower() for keyword in important_keywords):
                key_points.append(sentence.strip() + '.')
        
        # If no key points found, return first few sentences
        if not key_points:
            key_points = [s.strip() + '.' for s in sentences[:3]]
        
        return key_points[:5]  # Return top 5
    
    def _extract_action_items(self, text: str) -> List[str]:
        """Extract action items from the transcript"""
        action_keywords = [
            'will', 'should', 'need to', 'must', 'have to', 'going to',
            'action item', 'todo', 'task', 'follow up', 'next step'
        ]
        
        sentences = [s.strip() for s in text.split('.') if len(s.strip()) > 15]
        action_items = []
        
        for sentence in sentences:
            if any(keyword in sentence.lower() for keyword in action_keywords):
                action_items.append(sentence.strip() + '.')
        
        return action_items[:5]  # Return top 5
    
    def _extract_decisions(self, text: str) -> List[str]:
        """Extract decisions made during the meeting"""
        decision_keywords = [
            'decided', 'agreed', 'concluded', 'resolved', 'determined',
            'approved', 'confirmed', 'decision', 'agreement'
        ]
        
        sentences = [s.strip() for s in text.split('.') if len(s.strip()) > 15]
        decisions = []
        
        for sentence in sentences:
            if any(keyword in sentence.lower() for keyword in decision_keywords):
                decisions.append(sentence.strip() + '.')
        
        return decisions[:5]  # Return top 5
    
    def _extract_participants(self, text: str) -> List[str]:
        """Extract participant names from transcript"""
        # Extract speaker labels
        speakers = set(re.findall(r'Speaker \d+', text))
        return sorted(list(speakers))
