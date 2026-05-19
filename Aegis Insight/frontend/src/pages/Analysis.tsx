import React, { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import { getAnalysis, getTimeline, getInsights } from '../api/client';
import './Analysis.css';

const Analysis: React.FC = () => {
  const { clipId } = useParams();
  const [analysis, setAnalysis] = useState<any>(null);
  const [insights, setInsights] = useState<any[]>([]);
  const [timeline, setTimeline] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const loadData = async () => {
      if (!clipId) return;
      try {
        const [analysisRes, insightsRes, timelineRes] = await Promise.all([
          getAnalysis(clipId),
          getInsights(clipId),
          getTimeline(clipId),
        ]);
        
        setAnalysis(analysisRes.data);
        setInsights(insightsRes.data.insights || []);
        setTimeline(timelineRes.data.events || []);
      } catch (error) {
        console.error('Failed to load analysis:', error);
      } finally {
        setLoading(false);
      }
    };

    loadData();
  }, [clipId]);

  if (loading) {
    return <div className="analysis-loading">Loading analysis...</div>;
  }

  return (
    <div className="analysis-page">
      <div className="analysis-container">
        <div className="analysis-header">
          <h1>Analysis Results</h1>
          <p>Clip ID: {clipId}</p>
        </div>

        {analysis && (
          <>
            <div className="metrics-section">
              <h2>Performance Metrics</h2>
              <div className="metrics">
                {analysis.mechanical_metrics && (
                  <>
                    <div className="metric">
                      <label>Accuracy</label>
                      <div className="value">{(analysis.mechanical_metrics.accuracy_percentage || 0).toFixed(1)}%</div>
                    </div>
                    <div className="metric">
                      <label>Time to Kill</label>
                      <div className="value">{(analysis.mechanical_metrics.time_to_kill || 0).toFixed(2)}s</div>
                    </div>
                    <div className="metric">
                      <label>Aim Consistency</label>
                      <div className="value">{(analysis.mechanical_metrics.aim_consistency || 0).toFixed(2)}</div>
                    </div>
                    <div className="metric">
                      <label>Crosshair Distance</label>
                      <div className="value">{(analysis.mechanical_metrics.average_crosshair_distance || 0).toFixed(1)}px</div>
                    </div>
                  </>
                )}
              </div>
            </div>

            <div className="timeline-section">
              <h2>Timeline of Events</h2>
              <div className="timeline">
                {timeline.length > 0 ? (
                  timeline.map((event, idx) => (
                    <div key={idx} className={`timeline-item ${event.severity}`}>
                      <div className="timeline-time">{event.timestamp.toFixed(1)}s</div>
                      <div className="timeline-content">
                        <p className="timeline-type">{event.type}</p>
                        <p className="timeline-desc">{event.description}</p>
                      </div>
                    </div>
                  ))
                ) : (
                  <p>No events detected</p>
                )}
              </div>
            </div>

            <div className="insights-section">
              <h2>Coaching Insights (Rule-Based)</h2>
              <div className="insights-grid">
                {insights.length > 0 ? (
                  insights.map((insight, idx) => (
                    <div key={idx} className="insight-box">
                      <h3>{insight.title}</h3>
                      <span className="category">{insight.category}</span>
                      <p>{insight.description}</p>
                      {insight.tips && insight.tips.length > 0 && (
                        <ul className="tips-list">
                          {insight.tips.map((tip: string, i: number) => (
                            <li key={i}>{tip}</li>
                          ))}
                        </ul>
                      )}
                    </div>
                  ))
                ) : (
                  <p>No insights available</p>
                )}
              </div>
            </div>
          </>
        )}
      </div>
    </div>
  );
};

export default Analysis;
