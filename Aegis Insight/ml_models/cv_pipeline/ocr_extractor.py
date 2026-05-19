"""
Optical Character Recognition (OCR) Pipeline
Extracts: health values, ammo counts, gold amounts, ability cooldowns
"""

from typing import Dict, Any, Optional, Tuple
import numpy as np


class OCRExtractor:
    """Extract text from UI elements using OCR"""
    
    def __init__(self):
        """Initialize OCR engine"""
        try:
            import pytesseract
            self.ocr_engine = pytesseract
        except ImportError:
            print("Warning: pytesseract not installed. Install with: pip install pytesseract")
            self.ocr_engine = None
    
    def extract_ui_values(self, frame: np.ndarray, roi: Tuple[int, int, int, int]) -> Dict[str, Any]:
        """
        Extract UI values from region of interest
        
        Args:
            frame: Frame image
            roi: Region (x1, y1, x2, y2)
            
        Returns:
            Dictionary of extracted values
        """
        if self.ocr_engine is None:
            return {}
        
        x1, y1, x2, y2 = roi
        cropped = frame[y1:y2, x1:x2]
        
        try:
            text = self.ocr_engine.image_to_string(cropped)
            return {'raw_text': text}
        except Exception as e:
            print(f"OCR error: {e}")
            return {}
    
    def extract_health(self, frame: np.ndarray) -> Optional[int]:
        """Extract health value from frame"""
        # Placeholder - implement game-specific health extraction
        return None
    
    def extract_ammo(self, frame: np.ndarray) -> Optional[Dict[str, int]]:
        """Extract ammo counts from frame"""
        # Placeholder - implement game-specific ammo extraction
        return None
    
    def extract_economy(self, frame: np.ndarray) -> Optional[int]:
        """Extract economy/gold value from frame"""
        # Placeholder - implement game-specific economy extraction
        return None


class UITemplateMatching:
    """Use template matching for robust UI element tracking"""
    
    @staticmethod
    def find_ui_element(frame: np.ndarray, template: np.ndarray, threshold: float = 0.8) -> Optional[Tuple[int, int]]:
        """
        Find UI element using template matching
        More robust than OCR to game updates
        """
        import cv2
        
        result = cv2.matchTemplate(frame, template, cv2.TM_CCOEFF)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
        
        if max_val > threshold:
            return max_loc
        return None
    
    @staticmethod
    def extract_ui_region(frame: np.ndarray, ui_templates: Dict[str, np.ndarray]) -> Dict[str, Any]:
        """Extract multiple UI elements using templates"""
        ui_state = {}
        
        for ui_name, template in ui_templates.items():
            location = UITemplateMatching.find_ui_element(frame, template)
            if location:
                ui_state[ui_name] = {
                    'detected': True,
                    'position': location
                }
            else:
                ui_state[ui_name] = {'detected': False}
        
        return ui_state
