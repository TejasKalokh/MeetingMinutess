from pydantic import BaseModel
from typing import List, Optional, Dict
from datetime import datetime


class TranscriptSegment(BaseModel):
    """Represents a segment of transcript with speaker and timestamp"""
    speaker: str
    start_time: float
    end_time: float
    text: str


class TranscriptResponse(BaseModel):
    """Response model for transcription"""
    transcript: str
    segments: List[TranscriptSegment]
    duration: float
    language: Optional[str] = None


class SummarySection(BaseModel):
    """Represents a section of the summary"""
    title: str
    items: List[str]


class SummaryResponse(BaseModel):
    """Response model for summarization"""
    summary: str
    key_points: List[str]
    action_items: List[str]
    decisions: List[str]
    participants: List[str]
    duration: float
    timestamp: datetime = datetime.now()


class ExportRequest(BaseModel):
    """Request model for exporting results"""
    format: str  # pdf, docx, markdown, txt
    transcript: str
    summary: SummaryResponse
    meeting_title: Optional[str] = "Meeting Summary"


class UploadResponse(BaseModel):
    """Response model for file upload"""
    filename: str
    file_path: str
    file_size: int
    message: str
