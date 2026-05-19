"""Configuration and environment settings"""

from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    # Application
    app_name: str = "Aegis Insight"
    app_version: str = "0.1.0"
    environment: str = "development"
    debug: bool = True
    
    # Server
    server_host: str = "0.0.0.0"
    server_port: int = 8000
    
    # CORS
    cors_origins: List[str] = ["http://localhost:3000", "http://localhost:8000"]
    
    # Database
    database_url: str = "sqlite:///./test.db"
    
    # File paths
    ffmpeg_path: str = "ffmpeg"
    upload_dir: str = "./uploads"
    temp_dir: str = "./temp"
    
    # Processing
    max_clip_duration: int = 600  # 10 minutes
    target_fps: int = 60
    target_resolution: str = "1080p"
    event_detection_fps: int = 5
    
    # Model paths
    yolo_model_path: str = "models/yolov8m.pt"
    transformer_model_path: str = "models/temporal_transformer.pt"
    
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
