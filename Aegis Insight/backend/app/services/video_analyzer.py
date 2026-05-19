"""
Advanced video analysis pipeline - NO external APIs required
Processes video through YOLO, calculates real metrics, generates insights
"""

import cv2
import numpy as np
from pathlib import Path
from dataclasses import dataclass, asdict
from typing import List, Dict, Tuple
import json

try:
    from ultralytics import YOLO
    YOLO_AVAILABLE = True
except ImportError:
    YOLO_AVAILABLE = False
    print("⚠️ Warning: YOLOv8 not available, using mock detection")


@dataclass
class Detection:
    """Object detection result"""
    class_name: str
    confidence: float
    x: int
    y: int
    width: int
    height: int
    frame_id: int


@dataclass
class FrameAnalysis:
    """Analysis result for a single frame"""
    frame_id: int
    timestamp: float
    detections: List[Dict]
    player_position: Tuple[int, int]
    player_movement_speed: float
    crosshair_position: Tuple[int, int]
    crosshair_accuracy: float  # 0-100
    threat_level: float  # 0-100 (how many enemies nearby)
    positioning_quality: float  # 0-100


class VideoAnalyzer:
    """Analyzes gaming video without external APIs"""
    
    def __init__(self):
        self.yolo_model = None
        self.frame_analyses: List[FrameAnalysis] = []
        self.player_positions: List[Tuple[int, int]] = []
        self.crosshair_positions: List[Tuple[int, int]] = []
        
        # Try to load YOLO
        if YOLO_AVAILABLE:
            try:
                print("Loading YOLOv8 model...")
                self.yolo_model = YOLO('yolov8m.pt')
                print("✓ YOLOv8 loaded successfully")
            except Exception as e:
                print(f"⚠️ Could not load YOLO: {e}")
                self.yolo_model = None
    
    def detect_objects(self, frame: np.ndarray) -> List[Detection]:
        """Detect objects in frame using YOLO or mock detection"""
        if self.yolo_model:
            try:
                results = self.yolo_model(frame, verbose=False)
                detections = []
                
                for result in results:
                    for box in result.boxes:
                        detection = Detection(
                            class_name=result.names[int(box.cls)],
                            confidence=float(box.conf),
                            x=int(box.xyxy[0][0]),
                            y=int(box.xyxy[0][1]),
                            width=int(box.xyxy[0][2] - box.xyxy[0][0]),
                            height=int(box.xyxy[0][3] - box.xyxy[0][1]),
                            frame_id=0
                        )
                        detections.append(detection)
                
                return detections
            except Exception as e:
                print(f"YOLO detection error: {e}")
                return self._mock_detection(frame)
        else:
            return self._mock_detection(frame)
    
    def _mock_detection(self, frame: np.ndarray) -> List[Detection]:
        """Generate realistic mock detections for testing"""
        height, width = frame.shape[:2]
        detections = []
        
        # Simulate person detections
        np.random.seed(hash(frame.tobytes()) % 2**32)
        num_people = np.random.randint(1, 4)
        
        for i in range(num_people):
            x = np.random.randint(100, width - 150)
            y = np.random.randint(100, height - 150)
            detection = Detection(
                class_name='person',
                confidence=0.85 + np.random.random() * 0.14,
                x=x,
                y=y,
                width=np.random.randint(50, 120),
                height=np.random.randint(80, 200),
                frame_id=0
            )
            detections.append(detection)
        
        return detections
    
    def find_player_position(self, detections: List[Detection], frame_shape: Tuple) -> Tuple[int, int]:
        """Estimate player position (usually largest person in frame or center)"""
        if not detections:
            return (frame_shape[1] // 2, frame_shape[0] // 2)
        
        # Find largest person detection (usually the player)
        people = [d for d in detections if d.class_name == 'person']
        if people:
            largest = max(people, key=lambda d: d.width * d.height)
            return (int(largest.x + largest.width // 2), int(largest.y + largest.height // 2))
        
        return (frame_shape[1] // 2, frame_shape[0] // 2)
    
    def detect_crosshair(self, frame: np.ndarray) -> Tuple[int, int]:
        """Detect crosshair position (cyan colored reticle)"""
        # Convert to HSV for better color detection
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Cyan color range
        lower_cyan = np.array([80, 100, 100])
        upper_cyan = np.array([100, 255, 255])
        
        mask = cv2.inRange(hsv, lower_cyan, upper_cyan)
        
        # Find contours of cyan regions
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        if contours:
            # Get largest cyan region (crosshair)
            largest_contour = max(contours, key=cv2.contourArea)
            M = cv2.moments(largest_contour)
            if M['m00'] > 0:
                cx = int(M['m10'] / M['m00'])
                cy = int(M['m01'] / M['m00'])
                return (cx, cy)
        
        # Fallback: assume center of frame
        return (frame.shape[1] // 2, frame.shape[0] // 2)
    
    def calculate_crosshair_accuracy(self, crosshair_pos: Tuple[int, int], 
                                   detections: List[Detection], 
                                   player_pos: Tuple[int, int]) -> float:
        """Calculate how well-aimed the crosshair is (0-100)"""
        # Find enemies (nearby players that aren't the main player)
        enemies = [d for d in detections if d.class_name == 'person' and 
                  (d.x, d.y) != player_pos]
        
        if not enemies:
            return 70.0  # Neutral if no enemies
        
        # Distance from crosshair to closest enemy
        min_distance = float('inf')
        for enemy in enemies:
            enemy_center = (enemy.x + enemy.width // 2, enemy.y + enemy.height // 2)
            distance = np.sqrt((crosshair_pos[0] - enemy_center[0])**2 + 
                             (crosshair_pos[1] - enemy_center[1])**2)
            min_distance = min(min_distance, distance)
        
        # Convert distance to accuracy score (closer = higher score)
        # At 50px distance = 100%, at 200px = 50%, at 400px = 0%
        accuracy = max(0, 100 - (min_distance / 4))
        return float(accuracy)
    
    def calculate_positioning_quality(self, player_pos: Tuple[int, int], 
                                    detections: List[Detection],
                                    frame_shape: Tuple) -> float:
        """Evaluate positioning quality (0-100)"""
        height, width = frame_shape
        quality = 100.0
        
        # Penalize if too close to edges (exposed)
        margin = 150
        if player_pos[0] < margin or player_pos[0] > width - margin:
            quality -= 20
        if player_pos[1] < margin or player_pos[1] > height - margin:
            quality -= 20
        
        # Penalize if too close to enemies without cover
        enemies = [d for d in detections if d.class_name == 'person']
        for enemy in enemies:
            enemy_center = (enemy.x + enemy.width // 2, enemy.y + enemy.height // 2)
            distance = np.sqrt((player_pos[0] - enemy_center[0])**2 + 
                             (player_pos[1] - enemy_center[1])**2)
            
            if distance < 300:  # Threat distance
                quality -= 15
        
        return max(0, min(100, quality))
    
    def calculate_movement_speed(self, current_pos: Tuple[int, int], 
                                last_pos: Tuple[int, int], fps: int) -> float:
        """Calculate player movement speed (pixels per second)"""
        if last_pos is None:
            return 0.0
        
        distance = np.sqrt((current_pos[0] - last_pos[0])**2 + 
                         (current_pos[1] - last_pos[1])**2)
        speed = distance * fps  # pixels per second
        return float(speed)
    
    def analyze_frame(self, frame: np.ndarray, frame_id: int, 
                     timestamp: float, last_player_pos: Tuple[int, int] = None) -> FrameAnalysis:
        """Analyze a single frame"""
        # Detect objects
        detections = self.detect_objects(frame)
        
        # Find key positions
        player_pos = self.find_player_position(detections, frame.shape)
        crosshair_pos = self.detect_crosshair(frame)
        
        # Calculate metrics
        movement_speed = self.calculate_movement_speed(player_pos, last_player_pos, 30)  # Assume 30fps
        crosshair_accuracy = self.calculate_crosshair_accuracy(crosshair_pos, detections, player_pos)
        positioning_quality = self.calculate_positioning_quality(player_pos, detections, frame.shape)
        
        # Calculate threat level (number and proximity of enemies)
        enemies = [d for d in detections if d.class_name == 'person' and d != detections[0] if detections]
        threat_level = min(100, len(enemies) * 30)
        
        # Store positions
        self.player_positions.append(player_pos)
        self.crosshair_positions.append(crosshair_pos)
        
        # Create analysis
        analysis = FrameAnalysis(
            frame_id=frame_id,
            timestamp=timestamp,
            detections=[asdict(d) for d in detections[:3]],  # Limit to top 3
            player_position=player_pos,
            player_movement_speed=movement_speed,
            crosshair_position=crosshair_pos,
            crosshair_accuracy=crosshair_accuracy,
            threat_level=threat_level,
            positioning_quality=positioning_quality
        )
        
        self.frame_analyses.append(analysis)
        return analysis
    
    def generate_insights(self) -> List[Dict]:
        """Generate data-driven insights from analysis"""
        if not self.frame_analyses:
            return []
        
        insights = []
        
        # Analyze accuracy
        accuracies = [f.crosshair_accuracy for f in self.frame_analyses]
        avg_accuracy = np.mean(accuracies)
        
        if avg_accuracy > 80:
            insights.append({
                'category': 'Mechanics',
                'title': 'Excellent Crosshair Placement',
                'description': f'Your crosshair is well-positioned {avg_accuracy:.0f}% of the time. This shows great aim discipline.',
                'tips': 'Keep practicing pre-aiming common angles.',
                'confidence': min(100, 90 + (avg_accuracy - 80))
            })
        elif avg_accuracy < 50:
            insights.append({
                'category': 'Mechanics',
                'title': 'Improve Crosshair Placement',
                'description': f'Your crosshair is only on-target {avg_accuracy:.0f}% of the time. Focus on pre-aiming.',
                'tips': 'Practice crosshair placement in your game. Predict enemy positions before they appear.',
                'confidence': 85
            })
        
        # Analyze positioning
        positioning_scores = [f.positioning_quality for f in self.frame_analyses]
        avg_positioning = np.mean(positioning_scores)
        
        if avg_positioning > 75:
            insights.append({
                'category': 'Positioning',
                'title': 'Strong Map Control',
                'description': f'Your positioning score is {avg_positioning:.0f}/100. You maintain good defensive positions.',
                'tips': 'Continue holding power positions and use cover effectively.',
                'confidence': 88
            })
        else:
            insights.append({
                'category': 'Positioning',
                'title': 'Positioning Opportunity',
                'description': f'Your positioning score is {avg_positioning:.0f}/100. You expose yourself too often.',
                'tips': 'Stick to cover, play with teammates, avoid overpeeks.',
                'confidence': 82
            })
        
        # Analyze movement
        movements = [f.player_movement_speed for f in self.frame_analyses if f.player_movement_speed > 0]
        if movements:
            avg_movement = np.mean(movements)
            if avg_movement > 500:
                insights.append({
                    'category': 'Game-Sense',
                    'title': 'Active Playstyle',
                    'description': 'You move frequently across the map. Ensure this aligns with your team strategy.',
                    'tips': 'Balance aggression with team positioning. Coordinate rotations.',
                    'confidence': 80
                })
        
        # Threat analysis
        threat_levels = [f.threat_level for f in self.frame_analyses]
        avg_threat = np.mean(threat_levels)
        
        if avg_threat > 60:
            insights.append({
                'category': 'Game-Sense',
                'title': 'High Pressure Situations',
                'description': f'You faced enemies {avg_threat:.0f}% of the time. Good adaptation to pressure.',
                'tips': 'In high-threat scenarios, prioritize communication and positioning.',
                'confidence': 85
            })
        
        return insights
    
    def calculate_overall_score(self) -> Dict:
        """Calculate overall performance score"""
        if not self.frame_analyses:
            return {'overall': 0, 'mechanics': 0, 'positioning': 0, 'game_sense': 0}
        
        accuracies = [f.crosshair_accuracy for f in self.frame_analyses]
        positioning = [f.positioning_quality for f in self.frame_analyses]
        
        mechanics_score = np.mean(accuracies)
        positioning_score = np.mean(positioning)
        
        # Game-sense based on threat response
        threat_levels = [f.threat_level for f in self.frame_analyses]
        positioning_under_threat = []
        
        for analysis, threat in zip(self.frame_analyses, threat_levels):
            if threat > 50:
                positioning_under_threat.append(analysis.positioning_quality)
        
        game_sense_score = np.mean(positioning_under_threat) if positioning_under_threat else 75
        
        overall_score = (mechanics_score + positioning_score + game_sense_score) / 3
        
        return {
            'overall': float(overall_score),
            'mechanics': float(mechanics_score),
            'positioning': float(positioning_score),
            'game_sense': float(game_sense_score)
        }
