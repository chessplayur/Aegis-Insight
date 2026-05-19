"""
Crosshair Detection and Analysis
Extracts: crosshair position, alignment to targets
"""

from typing import Tuple, Optional, Dict, Any
import numpy as np


class CrosshairDetector:
    """Detect and track crosshair position in gameplay"""
    
    # Common crosshair colors (RGB)
    CROSSHAIR_COLORS = {
        'white': (255, 255, 255),
        'cyan': (0, 255, 255),
        'yellow': (255, 255, 0),
        'red': (255, 0, 0),
    }
    
    @staticmethod
    def detect_crosshair(frame: np.ndarray, color_tolerance: int = 50) -> Optional[Tuple[int, int]]:
        """
        Detect crosshair center position
        
        Returns:
            (x, y) position of crosshair, or None if not detected
        """
        # Convert to HSV for better color detection
        import cv2
        hsv = cv2.cvtColor(frame, cv2.COLOR_RGB2HSV)
        
        # White/cyan detection (common crosshair colors)
        lower_white = np.array([0, 0, 200])
        upper_white = np.array([180, 50, 255])
        
        mask = cv2.inRange(hsv, lower_white, upper_white)
        contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        
        if contours:
            # Find largest contour (likely the crosshair)
            largest_contour = max(contours, key=cv2.contourArea)
            M = cv2.moments(largest_contour)
            
            if M['m00'] != 0:
                x = int(M['m10'] / M['m00'])
                y = int(M['m01'] / M['m00'])
                return (x, y)
        
        return None
    
    @staticmethod
    def calculate_alignment_error(
        crosshair_pos: Tuple[int, int],
        target_head_pos: Tuple[int, int]
    ) -> float:
        """
        Calculate distance from crosshair to target head
        Used for aim accuracy assessment
        """
        dx = crosshair_pos[0] - target_head_pos[0]
        dy = crosshair_pos[1] - target_head_pos[1]
        return np.sqrt(dx**2 + dy**2)
    
    @staticmethod
    def analyze_crosshair_movement(crosshair_history: list) -> Dict[str, Any]:
        """Analyze crosshair movement patterns"""
        if len(crosshair_history) < 2:
            return {}
        
        positions = np.array(crosshair_history)
        velocities = np.diff(positions, axis=0)
        
        return {
            'mean_velocity': float(np.mean(np.linalg.norm(velocities, axis=1))),
            'max_velocity': float(np.max(np.linalg.norm(velocities, axis=1))),
            'stability': float(np.std(velocities))
        }
