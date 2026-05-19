"""
Video processing pipeline - processes gaming videos end-to-end
"""

import cv2
import numpy as np
import asyncio
from pathlib import Path
from typing import Dict, List, Tuple
from datetime import datetime
import json

from app.services.video_analyzer import VideoAnalyzer


class VideoProcessor:
    """Processes gaming videos through ML pipeline"""
    
    def __init__(self, upload_dir: str = "./uploads", output_dir: str = "./outputs"):
        self.upload_dir = Path(upload_dir)
        self.output_dir = Path(output_dir)
        self.analyzer = VideoAnalyzer()
        
        # Create directories
        self.upload_dir.mkdir(exist_ok=True)
        self.output_dir.mkdir(exist_ok=True)
    
    async def process_video(self, video_path: str, clip_id: str) -> Dict:
        """
        Process video end-to-end:
        1. Load and normalize video
        2. Detect objects in frames
        3. Track player position
        4. Analyze metrics
        5. Generate insights
        """
        try:
            print(f"🎬 Processing video: {video_path}")
            
            # Load video
            cap = cv2.VideoCapture(video_path)
            if not cap.isOpened():
                raise ValueError("Could not open video file")
            
            fps = cap.get(cv2.CAP_PROP_FPS) or 30
            total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            video_duration = total_frames / fps
            
            print(f"  FPS: {fps}, Total Frames: {total_frames}, Duration: {video_duration:.2f}s")
            
            # Process every frame for simplicity (in production, could sample)
            frame_id = 0
            last_player_pos = None
            sample_rate = max(1, int(fps / 5))  # Process ~5 fps for efficiency
            
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                
                # Only analyze every sample_rate frames
                if frame_id % sample_rate == 0:
                    timestamp = frame_id / fps
                    analysis = self.analyzer.analyze_frame(
                        frame, 
                        frame_id, 
                        timestamp, 
                        last_player_pos
                    )
                    last_player_pos = analysis.player_position
                    
                    if (frame_id // sample_rate) % 30 == 0:
                        print(f"  Processed frame {frame_id}/{total_frames}")
                
                frame_id += 1
            
            cap.release()
            
            # Generate analysis results
            scores = self.analyzer.calculate_overall_score()
            insights = self.analyzer.generate_insights()
            heatmap_data = self._generate_heatmap()
            timeline_data = self._generate_timeline()
            key_moments = self._identify_key_moments()
            
            results = {
                'clip_id': clip_id,
                'timestamp': datetime.now().isoformat(),
                'video_duration': video_duration,
                'frames_analyzed': len(self.analyzer.frame_analyses),
                'fps': fps,
                'scores': scores,
                'insights': insights,
                'heatmap_data': heatmap_data,
                'timeline_data': timeline_data,
                'key_moments': key_moments,
                'frame_analyses': [
                    {
                        'frame_id': f.frame_id,
                        'timestamp': f.timestamp,
                        'crosshair_accuracy': f.crosshair_accuracy,
                        'positioning_quality': f.positioning_quality,
                        'threat_level': f.threat_level,
                        'player_position': f.player_position,
                        'crosshair_position': f.crosshair_position
                    }
                    for f in self.analyzer.frame_analyses
                ],
                'mechanical_metrics': {
                    'accuracy': scores['mechanics'],
                    'avg_reaction_time': self._estimate_reaction_time(),
                    'crosshair_consistency': self._calculate_consistency()
                },
                'positioning_issues': {
                    'crosshair_issues': self._count_poor_crosshair(),
                    'position_issues': self._count_poor_positioning()
                }
            }
            
            print(f"✓ Video analysis complete!")
            print(f"  Overall Score: {scores['overall']:.1f}/100")
            print(f"  Mechanics: {scores['mechanics']:.1f}")
            print(f"  Positioning: {scores['positioning']:.1f}")
            print(f"  Game-Sense: {scores['game_sense']:.1f}")
            
            return results
            
        except Exception as e:
            print(f"❌ Error processing video: {e}")
            raise
    
    def _generate_heatmap(self) -> List[Dict]:
        """Generate player position heatmap data"""
        if not self.analyzer.player_positions:
            return []
        
        # Create grid-based heatmap
        grid_size = 100
        heatmap = {}
        
        for x, y in self.analyzer.player_positions:
            grid_x = (x // grid_size) * grid_size
            grid_y = (y // grid_size) * grid_size
            key = f"{grid_x},{grid_y}"
            heatmap[key] = heatmap.get(key, 0) + 1
        
        # Convert to list format
        return [
            {
                'x': int(k.split(',')[0]),
                'y': int(k.split(',')[1]),
                'intensity': v,
                'percentage': round(100 * v / len(self.analyzer.player_positions), 2)
            }
            for k, v in sorted(heatmap.items(), key=lambda x: x[1], reverse=True)[:15]
        ]
    
    def _generate_timeline(self) -> List[Dict]:
        """Generate timeline of key metrics over time"""
        timeline = []
        
        for analysis in self.analyzer.frame_analyses[::max(1, len(self.analyzer.frame_analyses) // 20)]:  # Sample 20 points
            timeline.append({
                'timestamp': round(analysis.timestamp, 2),
                'accuracy': round(analysis.crosshair_accuracy, 1),
                'positioning': round(analysis.positioning_quality, 1),
                'threat_level': round(analysis.threat_level, 1)
            })
        
        return timeline
    
    def _identify_key_moments(self) -> List[Dict]:
        """Identify important moments in the video"""
        moments = []
        
        if not self.analyzer.frame_analyses:
            return moments
        
        # Find peak threat moments
        threats = [(i, f.threat_level) for i, f in enumerate(self.analyzer.frame_analyses)]
        if threats:
            high_threat = max(threats, key=lambda x: x[1])
            moments.append({
                'type': 'high_threat',
                'timestamp': self.analyzer.frame_analyses[high_threat[0]].timestamp,
                'description': f'Maximum threat level ({high_threat[1]:.0f})',
                'frame_id': high_threat[0]
            })
        
        # Find best positioning
        positioning = [(i, f.positioning_quality) for i, f in enumerate(self.analyzer.frame_analyses)]
        if positioning:
            best_pos = max(positioning, key=lambda x: x[1])
            moments.append({
                'type': 'best_position',
                'timestamp': self.analyzer.frame_analyses[best_pos[0]].timestamp,
                'description': f'Optimal positioning (score: {best_pos[1]:.0f})',
                'frame_id': best_pos[0]
            })
        
        # Find best accuracy moment
        accuracies = [(i, f.crosshair_accuracy) for i, f in enumerate(self.analyzer.frame_analyses)]
        if accuracies:
            best_acc = max(accuracies, key=lambda x: x[1])
            moments.append({
                'type': 'best_accuracy',
                'timestamp': self.analyzer.frame_analyses[best_acc[0]].timestamp,
                'description': f'Best crosshair accuracy ({best_acc[1]:.0f}%)',
                'frame_id': best_acc[0]
            })
        
        return moments
    
    def _estimate_reaction_time(self) -> float:
        """Estimate average reaction time from movement patterns"""
        if len(self.analyzer.player_positions) < 2:
            return 150.0
        
        # Movement changes indicate reactions
        distances = []
        for i in range(1, len(self.analyzer.player_positions)):
            p1 = self.analyzer.player_positions[i-1]
            p2 = self.analyzer.player_positions[i]
            dist = np.sqrt((p2[0] - p1[0])**2 + (p2[1] - p1[1])**2)
            distances.append(dist)
        
        # Assume movement changes ~200ms after stimulus
        avg_reaction_time = 150 + (np.mean(distances) / 5) if distances else 200
        return float(min(500, max(100, avg_reaction_time)))
    
    def _calculate_consistency(self) -> float:
        """Calculate crosshair placement consistency (0-100)"""
        if not self.analyzer.frame_analyses:
            return 0.0
        
        accuracies = [f.crosshair_accuracy for f in self.analyzer.frame_analyses]
        # Consistency is inverse of standard deviation
        std_dev = np.std(accuracies)
        consistency = max(0, 100 - std_dev)
        return float(consistency)
    
    def _count_poor_crosshair(self) -> int:
        """Count frames with poor crosshair placement"""
        return sum(1 for f in self.analyzer.frame_analyses if f.crosshair_accuracy < 40)
    
    def _count_poor_positioning(self) -> int:
        """Count frames with poor positioning"""
        return sum(1 for f in self.analyzer.frame_analyses if f.positioning_quality < 40)


# Async wrapper for background processing
async def process_video_async(clip_id: str, job_id: str, video_path: str):
    """
    Async wrapper for video processing that saves results to cache
    """
    try:
        processor = VideoProcessor()
        results = await processor.process_video(video_path, clip_id)
        
        # Import cache and save results
        from app.routes.analytics import analysis_cache
        analysis_cache[clip_id] = results
        
        print(f"✓ Analysis cached for clip: {clip_id}")
        return results
    except Exception as e:
        print(f"❌ Failed to process video {clip_id}: {e}")
        raise
