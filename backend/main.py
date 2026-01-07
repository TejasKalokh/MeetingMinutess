from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse, JSONResponse
from dotenv import load_dotenv
import os
import shutil
from pathlib import Path
from datetime import datetime
import io

from models.schemas import (
    TranscriptResponse, SummaryResponse, UploadResponse,
    TranscriptSegment
)
from services.transcription import TranscriptionService
from services.summarization import SummarizationService
from services.export import ExportService

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="SmartMeet API",
    description="AI-Powered Meeting Summarizer API",
    version="1.0.0"
)

# CORS configuration
origins = os.getenv("CORS_ORIGINS", "http://localhost:5173,http://localhost:3000").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create upload directory
UPLOAD_DIR = Path(os.getenv("UPLOAD_DIR", "./uploads"))
UPLOAD_DIR.mkdir(exist_ok=True)

# Initialize services
WHISPER_MODEL = os.getenv("WHISPER_MODEL", "base")
SUMMARIZATION_MODEL = os.getenv("SUMMARIZATION_MODEL", "facebook/bart-large-cnn")

print("Initializing AI services...")
transcription_service = TranscriptionService(model_name=WHISPER_MODEL)
summarization_service = SummarizationService(model_name=SUMMARIZATION_MODEL)
export_service = ExportService()
print("All services initialized successfully!")

# Store processed data temporarily (in production, use a database)
processed_data = {}


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "SmartMeet API is running!",
        "version": "1.0.0",
        "endpoints": {
            "upload": "/upload-audio",
            "process": "/process-audio",
            "export": "/export/{format}"
        }
    }


@app.post("/upload-audio", response_model=UploadResponse)
async def upload_audio(file: UploadFile = File(...)):
    """
    Upload audio file for processing
    
    Accepts: audio files (mp3, wav, m4a, ogg, etc.)
    """
    try:
        # Validate file
        if not file.filename:
            raise HTTPException(status_code=400, detail="No file provided")
        
        # Check file extension
        allowed_extensions = ['.mp3', '.wav', '.m4a', '.ogg', '.flac', '.webm', '.mp4']
        file_ext = Path(file.filename).suffix.lower()
        
        if file_ext not in allowed_extensions:
            raise HTTPException(
                status_code=400,
                detail=f"File type {file_ext} not supported. Allowed: {', '.join(allowed_extensions)}"
            )
        
        # Generate unique filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_filename = f"{timestamp}_{file.filename}"
        file_path = UPLOAD_DIR / safe_filename
        
        # Save file
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        file_size = file_path.stat().st_size
        
        return UploadResponse(
            filename=safe_filename,
            file_path=str(file_path),
            file_size=file_size,
            message="File uploaded successfully"
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")


@app.post("/process-audio")
async def process_audio(filename: str):
    """
    Process uploaded audio file: transcribe and summarize
    
    Args:
        filename: Name of the uploaded file
        
    Returns:
        Complete transcript and summary
    """
    try:
        file_path = UPLOAD_DIR / filename
        
        if not file_path.exists():
            raise HTTPException(status_code=404, detail="File not found")
        
        # Step 1: Transcribe audio
        print(f"Processing file: {filename}")
        transcript_data = transcription_service.transcribe_audio(str(file_path))
        
        # Step 2: Generate summary
        summary_data = summarization_service.generate_summary(transcript_data["transcript"])
        
        # Format transcript with timestamps
        formatted_transcript = transcription_service.format_transcript(transcript_data["segments"])
        
        # Prepare response
        summary_response = SummaryResponse(
            summary=summary_data["summary"],
            key_points=summary_data["key_points"],
            action_items=summary_data["action_items"],
            decisions=summary_data["decisions"],
            participants=summary_data["participants"],
            duration=transcript_data["duration"]
        )
        
        transcript_response = TranscriptResponse(
            transcript=formatted_transcript,
            segments=transcript_data["segments"],
            duration=transcript_data["duration"],
            language=transcript_data.get("language")
        )
        
        # Store for export
        processed_data[filename] = {
            "transcript": formatted_transcript,
            "summary": summary_data["summary"],
            "key_points": summary_data["key_points"],
            "action_items": summary_data["action_items"],
            "decisions": summary_data["decisions"],
            "participants": summary_data["participants"]
        }
        
        return {
            "transcript": transcript_response,
            "summary": summary_response,
            "status": "success"
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Processing failed: {str(e)}")


@app.get("/export/{format}")
async def export_summary(format: str, filename: str, meeting_title: str = "Meeting Summary"):
    """
    Export meeting summary in specified format
    
    Args:
        format: Export format (pdf, docx, markdown, txt)
        filename: Original audio filename
        meeting_title: Title for the meeting
        
    Returns:
        File download
    """
    try:
        if filename not in processed_data:
            raise HTTPException(status_code=404, detail="No processed data found for this file")
        
        data = processed_data[filename]
        
        if format.lower() == "pdf":
            content = export_service.export_to_pdf(data, meeting_title)
            media_type = "application/pdf"
            file_extension = "pdf"
        elif format.lower() == "docx":
            content = export_service.export_to_docx(data, meeting_title)
            media_type = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            file_extension = "docx"
        elif format.lower() == "markdown" or format.lower() == "md":
            content = export_service.export_to_markdown(data, meeting_title)
            media_type = "text/markdown"
            file_extension = "md"
        elif format.lower() == "txt":
            content = export_service.export_to_txt(data, meeting_title)
            media_type = "text/plain"
            file_extension = "txt"
        else:
            raise HTTPException(status_code=400, detail="Unsupported format. Use: pdf, docx, markdown, or txt")
        
        # Prepare file for download
        if isinstance(content, str):
            content = content.encode('utf-8')
        
        return StreamingResponse(
            io.BytesIO(content),
            media_type=media_type,
            headers={
                "Content-Disposition": f"attachment; filename=meeting_summary.{file_extension}"
            }
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Export failed: {str(e)}")


@app.delete("/cleanup/{filename}")
async def cleanup_file(filename: str):
    """Delete uploaded file and processed data"""
    try:
        file_path = UPLOAD_DIR / filename
        
        if file_path.exists():
            file_path.unlink()
        
        if filename in processed_data:
            del processed_data[filename]
        
        return {"message": "File cleaned up successfully"}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Cleanup failed: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8000))
    
    print(f"\n{'='*50}")
    print(f"🚀 Starting SmartMeet API Server")
    print(f"{'='*50}")
    print(f"📡 Server: http://{host}:{port}")
    print(f"📚 Docs: http://{host}:{port}/docs")
    print(f"{'='*50}\n")
    
    uvicorn.run(app, host=host, port=port, reload=True)
