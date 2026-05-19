"""Utility functions and helpers"""

from typing import Tuple
import hashlib


def generate_clip_id() -> str:
    """Generate unique clip identifier"""
    import uuid
    return str(uuid.uuid4())


def calculate_file_hash(file_path: str) -> str:
    """Calculate SHA256 hash of file"""
    sha256_hash = hashlib.sha256()
    with open(file_path, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()


def extract_game_from_ui(frame_data: dict) -> str:
    """
    Detect game title from UI elements in frame
    Returns: "valorant", "apex", "cs2", or "unknown"
    """
    # Placeholder - implement actual detection
    ui_elements = frame_data.get("ui_elements", [])
    
    # Look for game-specific UI markers
    if any("valorant" in str(e).lower() for e in ui_elements):
        return "valorant"
    elif any("apex" in str(e).lower() for e in ui_elements):
        return "apex"
    elif any("cs2" in str(e).lower() for e in ui_elements):
        return "cs2"
    
    return "unknown"


def normalize_coordinates(x: float, y: float, from_res: Tuple[int, int], to_res: Tuple[int, int]) -> Tuple[float, float]:
    """Convert coordinates between resolutions"""
    scale_x = to_res[0] / from_res[0]
    scale_y = to_res[1] / from_res[1]
    return (x * scale_x, y * scale_y)


def calculate_distance(point1: Tuple[float, float], point2: Tuple[float, float]) -> float:
    """Calculate Euclidean distance between two points"""
    return ((point1[0] - point2[0]) ** 2 + (point1[1] - point2[1]) ** 2) ** 0.5
