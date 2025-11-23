from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List, Dict
import os

# Import your service functions
from services.transcription import transcribe_audio
from services.diarization import diarize_audio
from services.align_transcript import align_transcript
from services.summarization import summarize_transcript
from services.report_generator import generate_pdf, generate_docx, generate_md

# Initialize FastAPI
app = FastAPI()

# Enable CORS for frontend (Next.js)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],  # Support both Next.js and Vite ports
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Directories
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# ==========================
# Pydantic Model for report
# ==========================
class ReportRequest(BaseModel):
    file_format: str = "pdf"
    meeting_title: str = "Meeting"
    aligned_transcript: List[Dict]
    summary: Dict
    file_name: str = None

# ==========================
# Health check endpoint
# ==========================
@app.get("/health")
async def health_check():
    """Check if the backend API is running"""
    return {
        "status": "healthy",
        "message": "Backend API is running successfully"
    }

# ==========================
# Upload & process audio
# ==========================
@app.post("/upload")
async def upload_audio(file: UploadFile = File(...)):
    # Save uploaded file
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as f:
        f.write(await file.read())

    # Step 1: Transcribe audio
    text = transcribe_audio(file_path)

    # Step 2: Speaker diarization
    diarization = diarize_audio(file_path)

    # Step 3: Align transcript with speakers
    aligned_transcript = align_transcript(text, diarization)

    # Step 4: Summarize and extract action items
    summary_data = summarize_transcript(aligned_transcript)

    # Return all data
    return {
        "message": f"File '{file.filename}' processed successfully!",
        "aligned_transcript": aligned_transcript,
        "summary": summary_data
    }

# ==========================
# Generate & download report
# ==========================
@app.post("/download_report")
async def download_report(request: ReportRequest):
    report_file = f"{request.meeting_title}.{request.file_format}"

    if request.file_format == "pdf":
        generate_pdf(report_file, request.aligned_transcript, request.summary, request.meeting_title)
    elif request.file_format == "docx":
        generate_docx(report_file, request.aligned_transcript, request.summary, request.meeting_title)
    elif request.file_format == "md":
        generate_md(report_file, request.aligned_transcript, request.summary, request.meeting_title)
    else:
        return {"error": "Unsupported file format"}

    return FileResponse(report_file, media_type="application/octet-stream", filename=report_file)
