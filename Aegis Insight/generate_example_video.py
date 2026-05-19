#!/usr/bin/env python
"""
Generate example gaming video for Aegis Insight testing
Creates a video with colored objects, movement, and scene changes
"""

import cv2
import numpy as np
import os

def create_example_video(output_path, duration_seconds=10, fps=60):
    """Create an example gaming video with objects and movement"""
    
    # Video settings
    width, height = 1920, 1080
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
    
    total_frames = duration_seconds * fps
    
    print(f"Generating example video: {output_path}")
    print(f"Duration: {duration_seconds}s @ {fps}fps = {total_frames} frames")
    
    for frame_idx in range(total_frames):
        # Create dark gaming background
        frame = np.zeros((height, width, 3), dtype=np.uint8)
        frame[:] = (20, 25, 40)  # Dark blue background
        
        progress = frame_idx / total_frames
        
        # Add grid for "gaming UI" effect
        for x in range(0, width, 100):
            cv2.line(frame, (x, 0), (x, height), (50, 60, 80), 1)
        for y in range(0, height, 100):
            cv2.line(frame, (0, y), (width, y), (50, 60, 80), 1)
        
        # Scene 1 (0-30% of video): Moving player indicator (circle)
        if progress < 0.3:
            player_x = int(200 + 800 * (progress / 0.3))
            player_y = int(height / 2)
            cv2.circle(frame, (player_x, player_y), 50, (0, 255, 0), -1)  # Green player
            cv2.putText(frame, "PLAYER", (player_x - 80, player_y - 70), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        # Scene 2 (30-60% of video): Multiple moving objects (enemies)
        elif progress < 0.6:
            scene_progress = (progress - 0.3) / 0.3
            
            # Enemy 1
            enemy1_x = int(400 + 600 * np.sin(scene_progress * np.pi * 2))
            enemy1_y = int(300 + 200 * np.cos(scene_progress * np.pi * 2))
            cv2.circle(frame, (enemy1_x, enemy1_y), 40, (0, 0, 255), -1)  # Red enemy
            cv2.putText(frame, "E1", (enemy1_x - 30, enemy1_y), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
            
            # Enemy 2
            enemy2_x = int(1200 + 400 * np.cos(scene_progress * np.pi * 1.5))
            enemy2_y = int(500 + 250 * np.sin(scene_progress * np.pi * 1.5))
            cv2.circle(frame, (enemy2_x, enemy2_y), 35, (0, 0, 255), -1)
            cv2.putText(frame, "E2", (enemy2_x - 30, enemy2_y), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
            
            # Player position
            player_x = int(960 + 300 * np.sin(scene_progress * np.pi))
            player_y = int(540)
            cv2.circle(frame, (player_x, player_y), 50, (0, 255, 0), -1)
            cv2.putText(frame, "PLAYER", (player_x - 80, player_y - 70), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            # Crosshair at player position
            size = 30
            cv2.line(frame, (player_x - size, player_y), (player_x + size, player_y), (0, 255, 255), 2)
            cv2.line(frame, (player_x, player_y - size), (player_x, player_y + size), (0, 255, 255), 2)
            cv2.circle(frame, (player_x, player_y), 5, (0, 255, 255), -1)
        
        # Scene 3 (60-100% of video): Fast-paced action
        else:
            scene_progress = (progress - 0.6) / 0.4
            
            # Multiple enemies moving rapidly
            for i in range(3):
                angle = (scene_progress * np.pi * 4) + (i * 2 * np.pi / 3)
                x = int(960 + 500 * np.cos(angle))
                y = int(540 + 300 * np.sin(angle))
                cv2.circle(frame, (x, y), 35, (0, 0, 255), -1)
                cv2.putText(frame, f"E{i+1}", (x - 30, y), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
            
            # Player in center
            player_x = 960
            player_y = 540
            cv2.circle(frame, (player_x, player_y), 50, (0, 255, 0), -1)
            cv2.putText(frame, "PLAYER", (player_x - 80, player_y - 70), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            # Animated crosshair
            offset = int(20 * np.sin(scene_progress * np.pi * 8))
            size = 40 + offset
            cv2.line(frame, (player_x - size, player_y), (player_x + size, player_y), (0, 255, 255), 2)
            cv2.line(frame, (player_x, player_y - size), (player_x, player_y + size), (0, 255, 255), 2)
            cv2.circle(frame, (player_x, player_y), 8, (0, 255, 255), -1)
            
            # Show weapon indicator
            cv2.putText(frame, "RIFLE", (100, 150), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 255), 3)
            cv2.putText(frame, f"AMMO: {int(150 * (1 - scene_progress))}", (100, 200), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
        
        # Add HUD elements (health, ammo, minimap)
        cv2.rectangle(frame, (50, 50), (250, 150), (100, 100, 100), 2)
        cv2.putText(frame, "HEALTH: 100", (70, 90), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.putText(frame, "ARMOR: 75", (70, 130), cv2.FONT_HERSHEY_SIMPLEX, 1, (100, 200, 255), 2)
        
        # Minimap
        minimap_x, minimap_y = width - 250, 50
        cv2.rectangle(frame, (minimap_x, minimap_y), (minimap_x + 200, minimap_y + 200), (100, 100, 100), 2)
        cv2.putText(frame, "MINIMAP", (minimap_x + 40, minimap_y + 20), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (100, 150, 255), 1)
        
        # Frame counter and timestamp
        cv2.putText(frame, f"Frame: {frame_idx}/{total_frames}", (width//2 - 150, 100), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, (200, 200, 200), 2)
        cv2.putText(frame, f"Time: {frame_idx/fps:.2f}s", (width//2 - 100, 140), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (200, 200, 200), 1)
        
        # Write frame
        out.write(frame)
        
        # Progress indication
        if (frame_idx + 1) % 60 == 0:
            print(f"  Generated {frame_idx + 1}/{total_frames} frames ({100*(frame_idx+1)/total_frames:.1f}%)")
    
    out.release()
    print(f"✓ Video created successfully: {output_path}")
    print(f"  File size: {os.path.getsize(output_path) / (1024*1024):.2f} MB")

if __name__ == "__main__":
    # Create output directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(script_dir, "example_gameplay.mp4")
    
    # Generate video (10 seconds at 60fps = 600 frames)
    create_example_video(output_path, duration_seconds=10, fps=60)
    
    print("\n✓ Example video ready for testing!")
    print(f"  Location: {output_path}")
    print("  Upload this to the dashboard to test Aegis Insight")
