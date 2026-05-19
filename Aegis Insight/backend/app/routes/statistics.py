"""Statistical analysis routes - Non-AI metrics and comparisons"""

from fastapi import APIRouter, HTTPException
from app.services.statistics_service import (
    calculate_statistics,
    compare_to_benchmarks,
    get_default_benchmarks,
    analyze_trends
)
from app.routes.analysis import get_analysis

router = APIRouter()


@router.get("/statistics/{clip_id}/benchmarks")
async def get_benchmark_comparison(clip_id: str):
    """
    Compare clip analysis against default benchmarks
    
    Returns:
        - Comparison results with percentiles and ratings
    """
    try:
        analysis_data = await get_analysis(clip_id)
        benchmarks = get_default_benchmarks()
        comparison = compare_to_benchmarks(analysis_data, benchmarks)
        
        return {
            "clip_id": clip_id,
            "comparison": comparison,
            "benchmarks": benchmarks
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate comparison: {str(e)}")


@router.post("/statistics/trends")
async def get_performance_trends(historical_data: list):
    """
    Analyze performance trends over multiple sessions
    
    Args:
        historical_data: List of analysis results from multiple sessions
        
    Returns:
        - Trend analysis with improvements and regressions
    """
    try:
        trends = analyze_trends(historical_data)
        
        return {
            "trends": trends
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to analyze trends: {str(e)}")
