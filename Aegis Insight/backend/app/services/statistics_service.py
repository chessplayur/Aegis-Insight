"""Statistical analysis service - Non-AI metrics and comparisons"""

from typing import List, Dict, Any
import numpy as np


def calculate_statistics(metrics: List[float]) -> Dict[str, float]:
    """
    Calculate basic statistics for a list of metrics
    
    Args:
        metrics: List of numerical values
        
    Returns:
        Dictionary with statistical measures
    """
    if not metrics:
        return {
            "mean": 0.0,
            "median": 0.0,
            "std_dev": 0.0,
            "min": 0.0,
            "max": 0.0,
            "count": 0
        }
    
    metrics_array = np.array(metrics)
    
    return {
        "mean": float(np.mean(metrics_array)),
        "median": float(np.median(metrics_array)),
        "std_dev": float(np.std(metrics_array)),
        "min": float(np.min(metrics_array)),
        "max": float(np.max(metrics_array)),
        "count": len(metrics)
    }


def compare_to_benchmarks(analysis_data: Dict[str, Any], benchmarks: Dict[str, float]) -> Dict[str, Any]:
    """
    Compare user performance against predefined benchmarks
    
    Args:
        analysis_data: User's analysis results
        benchmarks: Benchmark values to compare against
        
    Returns:
        Comparison results with percentiles and ratings
    """
    mechanical_metrics = analysis_data.get("mechanical_metrics", {})
    
    comparisons = {}
    
    # Compare accuracy
    user_accuracy = mechanical_metrics.get("accuracy_percentage", 0)
    benchmark_accuracy = benchmarks.get("accuracy", 70.0)
    accuracy_diff = user_accuracy - benchmark_accuracy
    accuracy_percentile = min(100, max(0, (user_accuracy / benchmark_accuracy) * 100))
    
    comparisons["accuracy"] = {
        "user_value": user_accuracy,
        "benchmark": benchmark_accuracy,
        "difference": accuracy_diff,
        "percentile": accuracy_percentile,
        "rating": "Excellent" if accuracy_diff >= 10 else "Good" if accuracy_diff >= 0 else "Needs Improvement"
    }
    
    # Compare time to kill
    user_ttk = mechanical_metrics.get("time_to_kill", 0)
    benchmark_ttk = benchmarks.get("time_to_kill", 1.0)
    ttk_diff = benchmark_ttk - user_ttk  # Lower is better
    ttk_percentile = min(100, max(0, (benchmark_ttk / user_ttk) * 100 if user_ttk > 0 else 0))
    
    comparisons["time_to_kill"] = {
        "user_value": user_ttk,
        "benchmark": benchmark_ttk,
        "difference": ttk_diff,
        "percentile": ttk_percentile,
        "rating": "Excellent" if ttk_diff >= 0.2 else "Good" if ttk_diff >= 0 else "Needs Improvement"
    }
    
    # Compare crosshair distance
    user_crosshair = mechanical_metrics.get("average_crosshair_distance", 0)
    benchmark_crosshair = benchmarks.get("crosshair_distance", 15.0)
    crosshair_diff = benchmark_crosshair - user_crosshair  # Lower is better
    crosshair_percentile = min(100, max(0, (benchmark_crosshair / user_crosshair) * 100 if user_crosshair > 0 else 0))
    
    comparisons["crosshair_distance"] = {
        "user_value": user_crosshair,
        "benchmark": benchmark_crosshair,
        "difference": crosshair_diff,
        "percentile": crosshair_percentile,
        "rating": "Excellent" if crosshair_diff >= 5 else "Good" if crosshair_diff >= 0 else "Needs Improvement"
    }
    
    # Compare aim consistency
    user_consistency = mechanical_metrics.get("aim_consistency", 0)
    benchmark_consistency = benchmarks.get("aim_consistency", 0.75)
    consistency_diff = user_consistency - benchmark_consistency
    consistency_percentile = min(100, max(0, (user_consistency / benchmark_consistency) * 100 if benchmark_consistency > 0 else 0))
    
    comparisons["aim_consistency"] = {
        "user_value": user_consistency,
        "benchmark": benchmark_consistency,
        "difference": consistency_diff,
        "percentile": consistency_percentile,
        "rating": "Excellent" if consistency_diff >= 0.1 else "Good" if consistency_diff >= 0 else "Needs Improvement"
    }
    
    return comparisons


def get_default_benchmarks() -> Dict[str, float]:
    """
    Get default benchmark values for comparison
    
    Returns:
        Dictionary of benchmark metrics
    """
    return {
        "accuracy": 70.0,
        "time_to_kill": 1.0,
        "crosshair_distance": 15.0,
        "aim_consistency": 0.75
    }


def analyze_trends(historical_data: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Analyze performance trends over multiple sessions
    
    Args:
        historical_data: List of analysis results from multiple sessions
        
    Returns:
        Trend analysis with improvements and regressions
    """
    if not historical_data:
        return {
            "trend": "insufficient_data",
            "improvements": [],
            "regressions": [],
            "stable_metrics": []
        }
    
    # Extract metrics over time
    accuracies = [d.get("mechanical_metrics", {}).get("accuracy_percentage", 0) for d in historical_data]
    ttks = [d.get("mechanical_metrics", {}).get("time_to_kill", 0) for d in historical_data]
    crosshairs = [d.get("mechanical_metrics", {}).get("average_crosshair_distance", 0) for d in historical_data]
    consistencies = [d.get("mechanical_metrics", {}).get("aim_consistency", 0) for d in historical_data]
    
    # Calculate trends
    accuracy_trend = calculate_trend(accuracies)
    ttk_trend = calculate_trend(ttks, lower_is_better=True)
    crosshair_trend = calculate_trend(crosshairs, lower_is_better=True)
    consistency_trend = calculate_trend(consistencies)
    
    improvements = []
    regressions = []
    stable_metrics = []
    
    # Categorize trends
    if accuracy_trend == "improving":
        improvements.append("accuracy")
    elif accuracy_trend == "declining":
        regressions.append("accuracy")
    else:
        stable_metrics.append("accuracy")
    
    if ttk_trend == "improving":
        improvements.append("time_to_kill")
    elif ttk_trend == "declining":
        regressions.append("time_to_kill")
    else:
        stable_metrics.append("time_to_kill")
    
    if crosshair_trend == "improving":
        improvements.append("crosshair_placement")
    elif crosshair_trend == "declining":
        regressions.append("crosshair_placement")
    else:
        stable_metrics.append("crosshair_placement")
    
    if consistency_trend == "improving":
        improvements.append("aim_consistency")
    elif consistency_trend == "declining":
        regressions.append("aim_consistency")
    else:
        stable_metrics.append("aim_consistency")
    
    # Overall trend
    total_improvements = len(improvements)
    total_regressions = len(regressions)
    
    if total_improvements > total_regressions:
        overall_trend = "improving"
    elif total_regressions > total_improvements:
        overall_trend = "declining"
    else:
        overall_trend = "stable"
    
    return {
        "trend": overall_trend,
        "improvements": improvements,
        "regressions": regressions,
        "stable_metrics": stable_metrics,
        "detailed_trends": {
            "accuracy": accuracy_trend,
            "time_to_kill": ttk_trend,
            "crosshair_placement": crosshair_trend,
            "aim_consistency": consistency_trend
        }
    }


def calculate_trend(values: List[float], lower_is_better: bool = False) -> str:
    """
    Determine if a metric is improving, declining, or stable
    
    Args:
        values: List of metric values over time
        lower_is_better: Whether lower values are better (e.g., time to kill)
        
    Returns:
        Trend status: "improving", "declining", or "stable"
    """
    if len(values) < 2:
        return "insufficient_data"
    
    # Compare first and last values
    first = values[0]
    last = values[-1]
    
    # Calculate percent change
    if first == 0:
        return "stable"
    
    percent_change = ((last - first) / first) * 100
    
    # Determine trend
    if lower_is_better:
        if percent_change < -5:
            return "improving"
        elif percent_change > 5:
            return "declining"
        else:
            return "stable"
    else:
        if percent_change > 5:
            return "improving"
        elif percent_change < -5:
            return "declining"
        else:
            return "stable"
