import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { uploadVideo } from '../api/client';
import './Upload.css';

const Upload: React.FC = () => {
  const navigate = useNavigate();
  const [file, setFile] = useState<File | null>(null);
  const [gameTitle, setGameTitle] = useState('valorant');
  const [uploading, setUploading] = useState(false);
  const [dragActive, setDragActive] = useState(false);

  const handleDrag = (e: React.DragEvent) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === 'dragenter' || e.type === 'dragover') {
      setDragActive(true);
    } else if (e.type === 'dragleave') {
      setDragActive(false);
    }
  };

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);

    const files = e.dataTransfer.files;
    if (files && files[0]) {
      setFile(files[0]);
    }
  };

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0]);
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!file) {
      alert('Please select a file');
      return;
    }

    setUploading(true);
    try {
      const response = await uploadVideo(file, gameTitle);
      const clipId = response.data.clip_id;
      navigate(`/analysis/${clipId}`);
    } catch (error) {
      console.error('Upload failed:', error);
      alert('Upload failed. Please try again.');
    } finally {
      setUploading(false);
    }
  };

  return (
    <div className="upload-page">
      <div className="upload-container">
        <h1>Upload Gameplay Video</h1>
        <p className="subtitle">Let Aegis Insight analyze your gameplay</p>

        <form onSubmit={handleSubmit}>
          <div
            className={`drop-zone ${dragActive ? 'active' : ''}`}
            onDragEnter={handleDrag}
            onDragLeave={handleDrag}
            onDragOver={handleDrag}
            onDrop={handleDrop}
          >
            <input
              type="file"
              id="file-input"
              onChange={handleFileChange}
              accept="video/mp4,video/quicktime"
              style={{ display: 'none' }}
            />
            {file ? (
              <div className="file-selected">
                <span className="file-icon">📹</span>
                <p>{file.name}</p>
                <p className="file-size">{(file.size / 1024 / 1024).toFixed(2)} MB</p>
              </div>
            ) : (
              <div className="drop-content">
                <span className="drop-icon">⬆️</span>
                <p>Drag and drop your video here</p>
                <p className="or">or</p>
                <label htmlFor="file-input" className="browse-btn">
                  Browse Files
                </label>
              </div>
            )}
          </div>

          <div className="form-group">
            <label htmlFor="game-title">Game Title</label>
            <select
              id="game-title"
              value={gameTitle}
              onChange={(e) => setGameTitle(e.target.value)}
            >
              <option value="valorant">Valorant</option>
              <option value="apex">Apex Legends</option>
              <option value="cs2">CS2</option>
            </select>
          </div>

          <button
            type="submit"
            className="submit-btn"
            disabled={!file || uploading}
          >
            {uploading ? 'Uploading...' : 'Analyze Gameplay'}
          </button>
        </form>

        <div className="info-section">
          <h2>Supported Formats</h2>
          <ul>
            <li>✓ MP4 (.mp4)</li>
            <li>✓ MOV (.mov)</li>
            <li>✓ Max 10 minutes (600 seconds)</li>
            <li>✓ Auto-normalized to 1080p @ 60fps</li>
          </ul>

          <h2>What We Analyze</h2>
          <div className="features">
            <div className="feature">
              <span className="feature-icon">🎯</span>
              <h3>Mechanical Skills</h3>
              <p>Crosshair placement, accuracy, TTK</p>
            </div>
            <div className="feature">
              <span className="feature-icon">📍</span>
              <h3>Positioning</h3>
              <p>Spatial heatmaps & cover utilization</p>
            </div>
            <div className="feature">
              <span className="feature-icon">🧠</span>
              <h3>Game Sense</h3>
              <p>Decision-making & economy awareness</p>
            </div>
            <div className="feature">
              <span className="feature-icon">⚡</span>
              <h3>Groq AI Coaching</h3>
              <p>Fast LLM-powered insights</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Upload;
