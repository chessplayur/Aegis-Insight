import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api/v1';

export const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Video Upload
export const uploadVideo = (file: File, gameTitle: string) => {
  const formData = new FormData();
  formData.append('file', file);
  formData.append('game_title', gameTitle);
  return apiClient.post('/upload', formData, {
    headers: { 'Content-Type': 'multipart/form-data' },
  });
};

// Get Job Status
export const getJobStatus = (jobId: string) => {
  return apiClient.get(`/job/${jobId}`);
};

// Get Analysis Results
export const getAnalysis = (clipId: string) => {
  return apiClient.get(`/analysis/${clipId}`);
};

// Get Coaching Insights (Rule-based)
export const getInsights = (clipId: string) => {
  return apiClient.get(`/insights/${clipId}`);
};

// Get Performance Summary
export const getInsightsSummary = (clipId: string) => {
  return apiClient.get(`/insights/${clipId}/summary`);
};

// Get Heatmap
export const getHeatmap = (clipId: string) => {
  return apiClient.get(`/analysis/${clipId}/heatmap`);
};

// Get Timeline
export const getTimeline = (clipId: string) => {
  return apiClient.get(`/analysis/${clipId}/timeline`);
};

// Health Check
export const healthCheck = () => {
  return apiClient.get('/health');
};
