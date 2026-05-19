import React, { useEffect, useState } from 'react';
import { LineChart, Line, BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { getAnalysis, getInsights } from '../api/client';
import './Dashboard.css';

interface Clip {
  id: string;
  name: string;
  gameTitle: string;
  duration: number;
  status: string;
}

const Dashboard: React.FC = () => {
  const [clips, setClips] = useState<Clip[]>([]);
  const [selectedClip, setSelectedClip] = useState<Clip | null>(null);
  const [analysisData, setAnalysisData] = useState<any>(null);
  const [insights, setInsights] = useState<any[]>([]);

  // Mock data for demo
  useEffect(() => {
    const mockClips: Clip[] = [
      { id: '1', name: 'Match_Ascent_2024.mp4', gameTitle: 'valorant', duration: 47.5, status: 'completed' },
      { id: '2', name: 'Practice_Aim_Warmup.mp4', gameTitle: 'valorant', duration: 15.2, status: 'completed' },
      { id: '3', name: 'Ranked_Split.mp4', gameTitle: 'valorant', duration: 52.0, status: 'processing' },
    ];
    setClips(mockClips);
    if (mockClips.length > 0) {
      setSelectedClip(mockClips[0]);
    }
  }, []);

  useEffect(() => {
    if (selectedClip) {
      loadAnalysis(selectedClip.id);
    }
  }, [selectedClip]);

  const loadAnalysis = async (clipId: string) => {
    try {
      const analysisRes = await getAnalysis(clipId);
      setAnalysisData(analysisRes.data);
      
      const insightsRes = await getInsights(clipId);
      setInsights(insightsRes.data.insights || []);
    } catch (error) {
      console.error('Failed to load analysis:', error);
    }
  };

  const metricsData = [
    { name: 'Accuracy', value: 78.5 },
    { name: 'Positioning', value: 82.0 },
    { name: 'Game Sense', value: 75.5 },
  ];

  const performanceData = [
    { time: '0s', crosshairError: 15, positioning: 2 },
    { time: '10s', crosshairError: 12, positioning: 1 },
    { time: '20s', crosshairError: 18, positioning: 3 },
    { time: '30s', crosshairError: 10, positioning: 1 },
    { time: '40s', crosshairError: 14, positioning: 2 },
  ];

  return (
    <div className="dashboard">
      <div className="dashboard-grid">
        <div className="sidebar">
          <h2>Recent Clips</h2>
          <div className="clip-list">
            {clips.map((clip) => (
              <div
                key={clip.id}
                className={`clip-item ${selectedClip?.id === clip.id ? 'active' : ''}`}
                onClick={() => setSelectedClip(clip)}
              >
                <div className="clip-info">
                  <p className="clip-name">{clip.name}</p>
                  <span className={`status ${clip.status}`}>{clip.status}</span>
                </div>
                <p className="clip-duration">{clip.duration.toFixed(1)}s</p>
              </div>
            ))}
          </div>
        </div>

        <div className="main-content">
          {selectedClip && analysisData ? (
            <>
              <div className="analysis-header">
                <h2>{selectedClip.name}</h2>
                <p>{selectedClip.gameTitle.toUpperCase()} • {selectedClip.duration.toFixed(1)}s</p>
              </div>

              <div className="metrics-grid">
                {metricsData.map((metric) => (
                  <div key={metric.name} className="metric-card">
                    <h3>{metric.name}</h3>
                    <div className="metric-value">{metric.value}%</div>
                    <div className="metric-bar">
                      <div className="metric-fill" style={{ width: `${metric.value}%` }}></div>
                    </div>
                  </div>
                ))}
              </div>

              <div className="charts-section">
                <div className="chart-container">
                  <h3>Performance Over Time</h3>
                  <ResponsiveContainer width="100%" height={300}>
                    <LineChart data={performanceData}>
                      <CartesianGrid strokeDasharray="3 3" stroke="#333" />
                      <XAxis dataKey="time" stroke="#888" />
                      <YAxis stroke="#888" />
                      <Tooltip contentStyle={{ background: '#1a1a2e', border: '1px solid #00d4ff' }} />
                      <Legend />
                      <Line type="monotone" dataKey="crosshairError" stroke="#00d4ff" name="Crosshair Error (px)" />
                      <Line type="monotone" dataKey="positioning" stroke="#ff6b6b" name="Positioning Issues" />
                    </LineChart>
                  </ResponsiveContainer>
                </div>

                <div className="chart-container">
                  <h3>Mechanical Metrics</h3>
                  <ResponsiveContainer width="100%" height={300}>
                    <BarChart data={metricsData}>
                      <CartesianGrid strokeDasharray="3 3" stroke="#333" />
                      <XAxis dataKey="name" stroke="#888" />
                      <YAxis stroke="#888" />
                      <Tooltip contentStyle={{ background: '#1a1a2e', border: '1px solid #00d4ff' }} />
                      <Bar dataKey="value" fill="#00d4ff" name="Score (%)" />
                    </BarChart>
                  </ResponsiveContainer>
                </div>
              </div>

              <div className="insights-section">
                <h3>Coaching Insights (Rule-Based)</h3>
                <div className="insights-list">
                  {insights.length > 0 ? (
                    insights.map((insight, idx) => (
                      <div key={idx} className="insight-card">
                        <div className="insight-header">
                          <h4>{insight.title}</h4>
                          <span className="insight-category">{insight.category}</span>
                        </div>
                        <p>{insight.description}</p>
                        {insight.tips && insight.tips.length > 0 && (
                          <ul className="insight-tips">
                            {insight.tips.map((tip: string, i: number) => (
                              <li key={i}>💡 {tip}</li>
                            ))}
                          </ul>
                        )}
                      </div>
                    ))
                  ) : (
                    <p>Loading insights...</p>
                  )}
                </div>
              </div>
            </>
          ) : (
            <div className="loading">Loading analysis...</div>
          )}
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
