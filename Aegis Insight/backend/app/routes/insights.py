"""Rule-based coaching insights routes - No AI required"""

from fastapi import APIRouter, HTTPException
from datetime import datetime
from app.routes.analytics import analysis_cache

router = APIRouter()


@router.get("/insights/{clip_id}")
async def get_insights(clip_id: str):
    """
    Get coaching insights for a clip
    
    Returns:
        - List of structured coaching insights with recommendations
    """
    try:
        if clip_id not in analysis_cache:
            raise HTTPException(status_code=404, detail="Analysis not found. Process video first.")
        
        # Insights are generated during video processing in VideoAnalyzer
        analysis_data = analysis_cache[clip_id]
        insights = analysis_data.get('insights', [])
        
        return {
            "clip_id": clip_id,
            "insights": insights,
            "generated_at": datetime.now().isoformat()
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get insights: {str(e)}")


@router.get("/insights/{clip_id}/mechanics")
async def get_mechanics_insights(clip_id: str):
    """Get mechanics-focused insights"""
    try:
        if clip_id not in analysis_cache:
            raise HTTPException(status_code=404, detail="Analysis not found")
        
        analysis_data = analysis_cache[clip_id]
        all_insights = analysis_data.get('insights', [])
        
        # Filter for mechanics insights
        mechanics_insights = [i for i in all_insights if i.get('category') == 'Mechanics']
        
        return {
            "clip_id": clip_id,
            "category": "Mechanics",
            "insights": mechanics_insights
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get mechanics insights: {str(e)}")


@router.get("/insights/{clip_id}/positioning")
async def get_positioning_insights(clip_id: str):
    """Get positioning-focused insights"""
    try:
        if clip_id not in analysis_cache:
            raise HTTPException(status_code=404, detail="Analysis not found")
        
        analysis_data = analysis_cache[clip_id]
        all_insights = analysis_data.get('insights', [])
        
        # Filter for positioning insights
        positioning_insights = [i for i in all_insights if i.get('category') == 'Positioning']
        
        return {
            "clip_id": clip_id,
            "category": "Positioning",
            "insights": positioning_insights
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get positioning insights: {str(e)}")


@router.get("/insights/{clip_id}/game-sense")
async def get_game_sense_insights(clip_id: str):
    """Get game-sense focused insights"""
    try:
        if clip_id not in analysis_cache:
            raise HTTPException(status_code=404, detail="Analysis not found")
        
        analysis_data = analysis_cache[clip_id]
        all_insights = analysis_data.get('insights', [])
        
        # Filter for game-sense insights
        game_sense_insights = [i for i in all_insights if i.get('category') == 'Game-Sense']
        
        return {
            "clip_id": clip_id,
            "category": "Game-Sense",
            "insights": game_sense_insights
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get game-sense insights: {str(e)}")
