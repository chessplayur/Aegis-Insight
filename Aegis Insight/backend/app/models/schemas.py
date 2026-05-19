"""Database models for Aegis Insight"""

from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum


class GameTitleEnum(str, Enum):
    """Supported game titles"""
    VALORANT = "valorant"
    APEX = "apex"
    CS2 = "cs2"


class GameStateLog(BaseModel):
    """Represents a single frame's game state"""
    frame_id: int
    timestamp: float  # Video timestamp in seconds
    game_title: GameTitleEnum
    player_position: Optional[Dict[str, float]] = None  # {x, y, z}
    crosshair_position: Optional[Dict[str, float]] = None  # {x, y} screen coords
    ui_state: Optional[Dict[str, Any]] = None  # {health, ammo, gold, etc.}
    detected_entities: Optional[List[Dict[str, Any]]] = None
    
    class Config:
        use_enum_values = True


class UploadRequest(BaseModel):
    """Video upload request schema"""
    filename: str
    description: Optional[str] = None
    game_title: GameTitleEnum
    player_rank: Optional[str] = None


class VideoMetadata(BaseModel):
    """Video file metadata"""
    clip_id: str
    filename: str
    game_title: GameTitleEnum
    duration: float  # seconds
    fps: int
    resolution: str  # "1080p", "720p", etc.
    upload_time: datetime
    file_size: int  # bytes
    player_rank: Optional[str] = None
    status: str = "uploaded"  # uploaded, processing, completed, failed


class ProcessingJob(BaseModel):
    """Processing job tracking"""
    job_id: str
    clip_id: str
    status: str  # queued, processing, completed, failed
    progress: float  # 0.0 to 1.0
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    error_message: Optional[str] = None


class GameState(BaseModel):
    """Aggregate game state for analysis"""
    clip_id: str
    game_title: GameTitleEnum
    frames: List[GameStateLog]
    timeline: List[Dict[str, Any]]  # Key events timeline
    

class AnalysisResult(BaseModel):
    """Complete analysis output"""
    clip_id: str
    game_title: GameTitleEnum
    duration: float
    game_state: GameState
    mechanical_metrics: Optional[Dict[str, float]] = None  # TTK, accuracy, etc.
    positioning_issues: Optional[List[Dict[str, Any]]] = None
    heatmap_data: Optional[Dict[str, Any]] = None
    created_at: datetime


class CoachingInsight(BaseModel):
    """Groq AI-generated coaching insight"""
    clip_id: str
    insight_id: str
    category: str  # "positioning", "mechanics", "game_sense", "economy"
    title: str
    description: str
    detailed_explanation: str
    actionable_tips: List[str]
    video_timestamp: float  # When in the video this insight applies
    confidence_score: float  # 0.0 to 1.0
    related_frames: Optional[List[int]] = None
    generated_at: datetime


class ProPlayerState(BaseModel):
    """Reference state from pro-player dataset for comparison"""
    state_id: str
    game_title: GameTitleEnum
    scenario: str  # e.g., "anti-eco positioning"
    player_position: Dict[str, float]
    crosshair_placement: Dict[str, float]
    context: str
    rank: str  # "radiant", "immortal", etc.
    embedding: Optional[List[float]] = None  # For vector search in Pinecone


class SpatialHeatmap(BaseModel):
    """2D heatmap data for map overlay"""
    clip_id: str
    game_title: GameTitleEnum
    map_name: str
    heatmap_matrix: List[List[float]]  # 2D array of intensity values
    grid_resolution: int  # pixels per grid cell
    landmarks: Optional[List[Dict[str, Any]]] = None
    generated_at: datetime
