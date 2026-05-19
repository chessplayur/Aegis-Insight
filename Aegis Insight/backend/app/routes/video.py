"""Video upload and processing routes"""

from fastapi import APIRouter, UploadFile, File, HTTPException, BackgroundTasks
from fastapi.responses import JSONResponse
import uuid
from datetime import datetime
from pathlib import Path
import shutil
from app.services.video_processor import process_video_async

router = APIRouter()

# Create uploads directory
UPLOADS_DIR = Path("uploads")
UPLOADS_DIR.mkdir(exist_ok=True)


@router.post("/upload")
async def upload_video(
    file: UploadFile = File(...),
    game_title: str = "valorant",
    background_tasks: BackgroundTasks = None
):
    """
    Upload a video file for analysis
    
    Returns:
        - clip_id: Unique identifier for this clip
        - job_id: Processing job ID
        - status: Current processing status
    """
    if file.content_type not in ["video/mp4", "video/quicktime"]:
        raise HTTPException(status_code=400, detail="Only MP4 and MOV files supported")
    
    # Generate unique IDs
    clip_id = str(uuid.uuid4())
    job_id = str(uuid.uuid4())
    
    # Save file to disk
    file_extension = Path(file.filename).suffix
    saved_filename = f"{clip_id}{file_extension}"
    file_path = UPLOADS_DIR / saved_filename
    
    try:
        # Save uploaded file
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        print(f"✓ File saved: {file_path}")
        
        # Queue for processing
        if background_tasks:
            background_tasks.add_task(
                process_video_async,
                clip_id=clip_id,
                job_id=job_id,
                video_path=str(file_path)
            )
        
        return {
            "clip_id": clip_id,
            "job_id": job_id,
            "status": "processing",
            "message": "Video queued for processing"
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save file: {str(e)}")



@router.get("/job/{job_id}")
async def get_job_status(job_id: str):
    """Get processing job status"""
    # Placeholder - implement database lookup
    return {
        "job_id": job_id,
        "status": "processing",
        "progress": 0.45,
        "estimated_time_remaining": "2 minutes"
    }


@router.get("/video/{clip_id}")
async def get_video_metadata(clip_id: str):
    """Get video metadata"""
    # Placeholder - implement database lookup
    return {
        "clip_id": clip_id,
        "filename": f"clip_{clip_id}.mp4",
        "game_title": "valorant",
        "duration": 47.5,
        "fps": 60,
        "resolution": "1080p",
        "upload_time": datetime.now().isoformat(),
        "status": "completed"
    }
