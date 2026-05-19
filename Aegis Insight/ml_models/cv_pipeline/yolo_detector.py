"""
YOLOv8 Object Detection Pipeline
Detects: enemies, utility, crosshair, UI elements
"""

from typing import List, Dict, Any, Tuple
import numpy as np


class YOLODetector:
    """Wrapper for YOLOv8 object detection"""
    
    def __init__(self, model_path: str = "models/yolov8m.pt"):
        """Initialize YOLO model"""
        try:
            from ultralytics import YOLO
            self.model = YOLO(model_path)
        except ImportError:
            print("Warning: ultralytics not installed. Install with: pip install ultralytics")
            self.model = None
    
    def detect_frame(self, frame: np.ndarray) -> List[Dict[str, Any]]:
        """
        Run inference on a single frame
        
        Returns:
            List of detections with bbox, class, confidence
        """
        if self.model is None:
            return []
        
        results = self.model(frame, conf=0.5, verbose=False)
        detections = []
        
        for r in results:
            boxes = r.boxes
            for box in boxes:
                detection = {
                    'class': int(box.cls[0]),
                    'class_name': r.names[int(box.cls[0])],
                    'confidence': float(box.conf[0]),
                    'bbox': {
                        'x1': float(box.xyxy[0][0]),
                        'y1': float(box.xyxy[0][1]),
                        'x2': float(box.xyxy[0][2]),
                        'y2': float(box.xyxy[0][3]),
                    }
                }
                detections.append(detection)
        
        return detections
    
    def detect_batch(self, frames: List[np.ndarray]) -> List[List[Dict[str, Any]]]:
        """Run inference on multiple frames"""
        return [self.detect_frame(frame) for frame in frames]


class EntityClassifier:
    """Classify detected objects into game-specific categories"""
    
    GAME_ENTITIES = {
        'valorant': {
            'player': ['person', 'character'],
            'enemy': ['enemy_model', 'agent'],
            'projectile': ['bullet', 'utility', 'ability'],
            'ui': ['health', 'ammo', 'radar', 'map'],
        },
        'apex': {
            'legend': ['character', 'player_model'],
            'enemy': ['enemy'],
            'item': ['weapon', 'loot', 'ammo'],
        }
    }
    
    @staticmethod
    def classify(detections: List[Dict[str, Any]], game_title: str) -> Dict[str, List]:
        """Classify detections by entity type"""
        classified = {
            'enemies': [],
            'utilities': [],
            'ui_elements': [],
            'other': []
        }
        
        for detection in detections:
            class_name = detection['class_name'].lower()
            if 'person' in class_name or 'character' in class_name:
                classified['enemies'].append(detection)
            elif 'utility' in class_name or 'ability' in class_name:
                classified['utilities'].append(detection)
            elif 'ui' in class_name or 'health' in class_name or 'ammo' in class_name:
                classified['ui_elements'].append(detection)
            else:
                classified['other'].append(detection)
        
        return classified
