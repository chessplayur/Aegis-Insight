"""
Advanced analysis endpoints with full analytics
No external APIs - all processing is local
"""

from fastapi import APIRouter, HTTPException
from typing import Optional
import asyncio

# Global analysis cache
analysis_cache = {}


router = APIRouter(
    prefix="/api/v1/analysis",
    tags=["analysis"]
)


@router.get("/{clip_id}")
async def get_analysis(clip_id: str):
    """Get comprehensive analysis results for a video"""
    if clip_id not in analysis_cache:
        raise HTTPException(status_code=404, detail="Analysis not found. Process video first.")
    
    analysis = analysis_cache[clip_id]
    
    return {
        "clip_id": clip_id,
        "timestamp": analysis.get('timestamp'),
        "video_duration": analysis.get('video_duration'),
        "scores": analysis.get('scores'),
        "mechanical_metrics": analysis.get('mechanical_metrics'),
        "positioning_issues": analysis.get('positioning_issues'),
        "frames_analyzed": analysis.get('frames_analyzed')
    }


@router.get("/{clip_id}/analytics")
async def get_analytics(clip_id: str):
    """Get rich analytics dashboard data"""
    if clip_id not in analysis_cache:
        raise HTTPException(status_code=404, detail="Analysis not found")
    
    analysis = analysis_cache[clip_id]
    
    return {
        "scores": analysis.get('scores'),
        "heatmap_data": analysis.get('heatmap_data'),
        "timeline_data": analysis.get('timeline_data'),
        "key_moments": analysis.get('key_moments'),
        "video_duration": analysis.get('video_duration'),
        "frames_analyzed": analysis.get('frames_analyzed')
    }


@router.get("/{clip_id}/timeline")
async def get_timeline(clip_id: str):
    """Get metric timeline for chart visualization"""
    if clip_id not in analysis_cache:
        raise HTTPException(status_code=404, detail="Analysis not found")
    
    return {
        "timeline": analysis_cache[clip_id].get('timeline_data', [])
    }


@router.get("/{clip_id}/heatmap")
async def get_heatmap(clip_id: str):
    """Get player position heatmap data"""
    if clip_id not in analysis_cache:
        raise HTTPException(status_code=404, detail="Analysis not found")
    
    return {
        "heatmap": analysis_cache[clip_id].get('heatmap_data', [])
    }


@router.get("/{clip_id}/key-moments")
async def get_key_moments(clip_id: str):
    """Get identified key moments in the video"""
    if clip_id not in analysis_cache:
        raise HTTPException(status_code=404, detail="Analysis not found")
    
    return {
        "key_moments": analysis_cache[clip_id].get('key_moments', [])
    }


@router.get("/{clip_id}/frames")
async def get_frame_data(clip_id: str, start_frame: int = 0, limit: int = 100):
    """Get detailed frame-by-frame analysis data"""
    if clip_id not in analysis_cache:
        raise HTTPException(status_code=404, detail="Analysis not found")
    
    frames = analysis_cache[clip_id].get('frame_analyses', [])
    return {
        "total_frames": len(frames),
        "frames": frames[start_frame:start_frame + limit]
    }


@router.get("/{clip_id}/frame/{frame_id}")
async def get_single_frame(clip_id: str, frame_id: int):
    """Get detailed data for a specific frame"""
    if clip_id not in analysis_cache:
        raise HTTPException(status_code=404, detail="Analysis not found")
    
    frames = analysis_cache[clip_id].get('frame_analyses', [])
    for frame in frames:
        if frame['frame_id'] == frame_id:
            return frame
    
    raise HTTPException(status_code=404, detail="Frame not found")


def cache_analysis(clip_id: str, analysis_data: dict):
    """Internal function to cache analysis results"""
    analysis_cache[clip_id] = analysis_data
