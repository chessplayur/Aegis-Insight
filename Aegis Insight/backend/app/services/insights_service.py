"""Rule-based insights service - No AI required"""

from typing import List, Dict, Any


def get_rule_based_insights(analysis_data: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    Generate coaching insights using rule-based analysis
    
    Args:
        analysis_data: Analysis results from video processing
        
    Returns:
        List of coaching insights based on predefined rules
    """
    insights = []
    
    # Extract mechanical metrics
    mechanical_metrics = analysis_data.get("mechanical_metrics", {})
    
    # Accuracy insights
    accuracy = mechanical_metrics.get("accuracy_percentage", 0)
    if accuracy < 60:
        insights.append({
            "category": "mechanics",
            "title": "Low Accuracy Detected",
            "description": f"Your accuracy is {accuracy:.1f}%, which is below the recommended threshold of 60%.",
            "tips": [
                "Practice crosshair placement drills",
                "Focus on tracking targets smoothly",
                "Reduce sensitivity if crosshair movement is erratic"
            ]
        })
    elif accuracy < 75:
        insights.append({
            "category": "mechanics",
            "title": "Moderate Accuracy",
            "description": f"Your accuracy is {accuracy:.1f}%. Room for improvement.",
            "tips": [
                "Work on pre-aiming common angles",
                "Practice spray control patterns"
            ]
        })
    else:
        insights.append({
            "category": "mechanics",
            "title": "Good Accuracy",
            "description": f"Your accuracy is {accuracy:.1f}%. Keep it up!",
            "tips": [
                "Maintain current crosshair placement habits",
                "Focus on consistency in high-pressure situations"
            ]
        })
    
    # Crosshair distance insights
    crosshair_distance = mechanical_metrics.get("average_crosshair_distance", 0)
    if crosshair_distance > 20:
        insights.append({
            "category": "mechanics",
            "title": "Crosshair Placement Issues",
            "description": f"Average crosshair distance is {crosshair_distance:.1f}px from target.",
            "tips": [
                "Pre-aim corners and entry points",
                "Keep crosshair at head level",
                "Practice crosshair positioning on map landmarks"
            ]
        })
    
    # Time to kill insights
    time_to_kill = mechanical_metrics.get("time_to_kill", 0)
    if time_to_kill > 1.5:
        insights.append({
            "category": "mechanics",
            "title": "Slow Time to Kill",
            "description": f"Average time to kill is {time_to_kill:.2f}s.",
            "tips": [
                "Improve reaction time through aim trainers",
                "Practice spray control for faster eliminations",
                "Work on target acquisition speed"
            ]
        })
    
    # Positioning insights
    positioning_issues = analysis_data.get("positioning_issues_detected", 0)
    if positioning_issues > 3:
        insights.append({
            "category": "positioning",
            "title": "Multiple Positioning Errors",
            "description": f"Detected {positioning_issues} positioning issues in this clip.",
            "tips": [
                "Always have cover or retreat route",
                "Avoid standing in open areas",
                "Play closer to teammates for support"
            ]
        })
    elif positioning_issues > 0:
        insights.append({
            "category": "positioning",
            "title": "Positioning Improvement Needed",
            "description": f"Detected {positioning_issues} positioning issue(s).",
            "tips": [
                "Review positioning at key moments",
                "Study professional player positioning on this map"
            ]
        })
    
    # Aim consistency insights
    aim_consistency = mechanical_metrics.get("aim_consistency", 0)
    if aim_consistency < 0.7:
        insights.append({
            "category": "mechanics",
            "title": "Inconsistent Aim",
            "description": f"Aim consistency score is {aim_consistency:.2f}.",
            "tips": [
                "Practice aim training regularly",
                "Maintain consistent mouse sensitivity",
                "Focus on smooth tracking rather than jerky movements"
            ]
        })
    
    # Key moments analysis
    key_moments = analysis_data.get("key_moments", [])
    high_severity_moments = [m for m in key_moments if m.get("severity") == "high"]
    if high_severity_moments:
        insights.append({
            "category": "game_sense",
            "title": "Critical Moments Detected",
            "description": f"Found {len(high_severity_moments)} high-severity moments requiring attention.",
            "tips": [
                "Review these timestamps in your video",
                "Identify patterns in these critical errors",
                "Create specific drills to address these situations"
            ]
        })
    
    return insights


def get_performance_summary(analysis_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Generate a performance summary based on analysis data
    
    Args:
        analysis_data: Analysis results from video processing
        
    Returns:
        Performance summary with scores and recommendations
    """
    mechanical_metrics = analysis_data.get("mechanical_metrics", {})
    
    # Calculate overall score
    accuracy_score = min(mechanical_metrics.get("accuracy_percentage", 0) / 100, 1.0)
    aim_consistency_score = mechanical_metrics.get("aim_consistency", 0)
    crosshair_score = max(0, 1 - (mechanical_metrics.get("average_crosshair_distance", 0) / 30))
    ttk_score = max(0, 1 - (mechanical_metrics.get("time_to_kill", 0) / 2))
    
    overall_score = (accuracy_score * 0.3 + aim_consistency_score * 0.3 + 
                     crosshair_score * 0.2 + ttk_score * 0.2) * 100
    
    # Determine performance tier
    if overall_score >= 85:
        tier = "Excellent"
    elif overall_score >= 70:
        tier = "Good"
    elif overall_score >= 55:
        tier = "Average"
    else:
        tier = "Needs Improvement"
    
    return {
        "overall_score": round(overall_score, 1),
        "tier": tier,
        "breakdown": {
            "accuracy": round(accuracy_score * 100, 1),
            "aim_consistency": round(aim_consistency_score * 100, 1),
            "crosshair_placement": round(crosshair_score * 100, 1),
            "time_to_kill": round(ttk_score * 100, 1)
        },
        "recommendation": get_tier_recommendation(tier)
    }


def get_tier_recommendation(tier: str) -> str:
    """Get recommendation based on performance tier"""
    recommendations = {
        "Excellent": "Outstanding performance! Focus on maintaining consistency and helping teammates.",
        "Good": "Strong performance. Work on eliminating the few remaining weaknesses.",
        "Average": "Decent performance with room for growth. Focus on one area at a time.",
        "Needs Improvement": "Focus on fundamentals. Practice regularly and review your gameplay."
    }
    return recommendations.get(tier, "Keep practicing and reviewing your gameplay.")
