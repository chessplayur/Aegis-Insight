"""Export routes - Export analysis data to various formats"""

from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from datetime import datetime
import json
from typing import Dict, Any

router = APIRouter()


@router.get("/export/{clip_id}/json")
async def export_analysis_json(clip_id: str):
    """
    Export analysis results as JSON
    
    Returns:
        - JSON file with complete analysis data
    """
    try:
        from app.routes.analysis import get_analysis
        from app.services.insights_service import get_rule_based_insights, get_performance_summary
        
        # Get analysis data
        analysis_data = await get_analysis(clip_id)
        
        # Get insights
        insights = get_rule_based_insights(analysis_data)
        
        # Get performance summary
        summary = get_performance_summary(analysis_data)
        
        # Create export data
        export_data = {
            "clip_id": clip_id,
            "export_date": datetime.now().isoformat(),
            "analysis": analysis_data,
            "insights": insights,
            "performance_summary": summary
        }
        
        return JSONResponse(
            content=export_data,
            media_type="application/json",
            headers={
                "Content-Disposition": f"attachment; filename=aegis_insight_{clip_id}.json"
            }
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to export data: {str(e)}")


@router.get("/export/{clip_id}/summary")
async def export_analysis_summary(clip_id: str):
    """
    Export analysis summary as text
    
    Returns:
        - Text summary of analysis results
    """
    try:
        from app.routes.analysis import get_analysis
        from app.services.insights_service import get_rule_based_insights, get_performance_summary
        
        # Get analysis data
        analysis_data = await get_analysis(clip_id)
        
        # Get insights
        insights = get_rule_based_insights(analysis_data)
        
        # Get performance summary
        summary = get_performance_summary(analysis_data)
        
        # Create text summary
        text_summary = f"""
AEGIS INSIGHT - ANALYSIS SUMMARY
================================
Clip ID: {clip_id}
Export Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

PERFORMANCE SUMMARY
-------------------
Overall Score: {summary['overall_score']}%
Tier: {summary['tier']}
Recommendation: {summary['recommendation']}

Breakdown:
- Accuracy: {summary['breakdown']['accuracy']}%
- Aim Consistency: {summary['breakdown']['aim_consistency']}%
- Crosshair Placement: {summary['breakdown']['crosshair_placement']}%
- Time to Kill: {summary['breakdown']['time_to_kill']}%

MECHANICAL METRICS
------------------
Accuracy: {analysis_data.get('mechanical_metrics', {}).get('accuracy_percentage', 0):.1f}%
Time to Kill: {analysis_data.get('mechanical_metrics', {}).get('time_to_kill', 0):.2f}s
Aim Consistency: {analysis_data.get('mechanical_metrics', {}).get('aim_consistency', 0):.2f}
Crosshair Distance: {analysis_data.get('mechanical_metrics', {}).get('average_crosshair_distance', 0):.1f}px

COACHING INSIGHTS
-----------------
"""
        
        for insight in insights:
            text_summary += f"\n[{insight['category'].upper()}] {insight['title']}\n"
            text_summary += f"{insight['description']}\n"
            if insight.get('tips'):
                text_summary += "Tips:\n"
                for tip in insight['tips']:
                    text_summary += f"  - {tip}\n"
        
        return JSONResponse(
            content={"summary": text_summary},
            media_type="text/plain",
            headers={
                "Content-Disposition": f"attachment; filename=aegis_insight_{clip_id}_summary.txt"
            }
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to export summary: {str(e)}")
