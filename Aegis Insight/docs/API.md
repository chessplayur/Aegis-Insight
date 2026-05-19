# Aegis Insight API Documentation

## Base URL

```
http://localhost:8000/api/v1
```

## Authentication

Currently, API calls don't require authentication in development mode. In production, pass API key:

```
Headers:
X-API-Key: your_api_key
```

## Endpoints

### Health & Status

#### Check Health
```
GET /health
```

Response:
```json
{
  "status": "healthy",
  "service": "aegis-insight-backend",
  "version": "0.1.0"
}
```

#### Get Service Status
```
GET /status
```

Response:
```json
{
  "status": "operational",
  "database": "connected",
  "models_loaded": true,
  "groq_available": true,
  "pinecone_available": true
}
```

### Video Upload & Processing

#### Upload Video
```
POST /upload

Content-Type: multipart/form-data
Parameters:
  - file: video file (MP4/MOV)
  - game_title: "valorant" | "apex" | "cs2"
```

Response:
```json
{
  "clip_id": "uuid-string",
  "job_id": "uuid-string",
  "status": "queued",
  "message": "Video queued for processing"
}
```

#### Get Job Status
```
GET /job/{job_id}
```

Response:
```json
{
  "job_id": "uuid-string",
  "status": "processing",
  "progress": 0.45,
  "estimated_time_remaining": "2 minutes"
}
```

#### Get Video Metadata
```
GET /video/{clip_id}
```

Response:
```json
{
  "clip_id": "uuid-string",
  "filename": "clip_uuid.mp4",
  "game_title": "valorant",
  "duration": 47.5,
  "fps": 60,
  "resolution": "1080p",
  "upload_time": "2024-01-15T10:30:00Z",
  "status": "completed"
}
```

### Analysis Results

#### Get Complete Analysis
```
GET /analysis/{clip_id}
```

Response:
```json
{
  "clip_id": "uuid-string",
  "status": "completed",
  "game_title": "valorant",
  "duration": 47.5,
  "mechanical_metrics": {
    "average_crosshair_distance": 12.5,
    "time_to_kill": 1.2,
    "accuracy_percentage": 78.5,
    "aim_consistency": 0.82
  },
  "positioning_issues_detected": 3,
  "key_moments": [
    {
      "timestamp": 12.3,
      "event": "Poor positioning during eco",
      "severity": "high"
    }
  ],
  "analysis_completed_at": "2024-01-15T10:35:00Z"
}
```

#### Get Spatial Heatmap
```
GET /analysis/{clip_id}/heatmap
```

Response:
```json
{
  "clip_id": "uuid-string",
  "map_name": "Split",
  "heatmap_data": {
    "grid": [[0.1, 0.2, ...], ...],
    "resolution": "32x32"
  },
  "landmarks": [
    {"name": "A Site", "x": 0.3, "y": 0.7},
    {"name": "B Site", "x": 0.8, "y": 0.4}
  ]
}
```

#### Get Event Timeline
```
GET /analysis/{clip_id}/timeline
```

Response:
```json
{
  "clip_id": "uuid-string",
  "events": [
    {
      "timestamp": 5.2,
      "type": "crosshair_placement_error",
      "description": "Crosshair aimed 15px too low",
      "severity": "medium"
    },
    {
      "timestamp": 12.8,
      "type": "positioning_error",
      "description": "Standing in exposed position",
      "severity": "high"
    }
  ]
}
```

### Coaching Insights (Groq AI)

#### Get Coaching Insights
```
GET /insights/{clip_id}
```

Response:
```json
{
  "clip_id": "uuid-string",
  "insights": [
    {
      "category": "mechanics",
      "title": "Crosshair Placement",
      "description": "Your crosshair was placed 30px too low",
      "tips": [
        "Practice crosshair placement at common headshot angles",
        "Review positioning against map landmarks"
      ]
    },
    {
      "category": "positioning",
      "title": "Map Control",
      "description": "You missed opportunities to take map control",
      "tips": [
        "Scout early with utility",
        "Play for information"
      ]
    }
  ],
  "generated_at": "2024-01-15T10:36:00Z"
}
```

#### Get Mechanics Insights
```
GET /insights/{clip_id}/mechanics
```

#### Get Positioning Insights
```
GET /insights/{clip_id}/positioning
```

#### Get Game Sense Insights
```
GET /insights/{clip_id}/game-sense
```

#### Compare to Pro Player
```
GET /insights/{clip_id}/compared-to-pro
```

Response:
```json
{
  "clip_id": "uuid-string",
  "comparison": {
    "similarity_score": 0.72,
    "reference_pro": "TenZ",
    "differences": [
      "Pro player positioned 2m further back",
      "Pro player had better crosshair tracking"
    ],
    "positives": [
      "Decision making was sound",
      "Team coordination was good"
    ]
  }
}
```

## Error Responses

All errors follow this format:

```json
{
  "detail": "Error message describing what went wrong"
}
```

Common status codes:
- `200`: Success
- `400`: Bad request (invalid parameters)
- `404`: Not found
- `500`: Server error

## Rate Limiting

Currently no rate limiting. Production implementation coming soon.

## Example Usage

### Python

```python
import requests
import json

BASE_URL = "http://localhost:8000/api/v1"

# Upload video
with open('gameplay.mp4', 'rb') as f:
    files = {'file': f}
    data = {'game_title': 'valorant'}
    response = requests.post(f"{BASE_URL}/upload", files=files, data=data)
    clip_id = response.json()['clip_id']
    print(f"Upload started: {clip_id}")

# Check analysis status
response = requests.get(f"{BASE_URL}/analysis/{clip_id}")
print(json.dumps(response.json(), indent=2))

# Get coaching insights
response = requests.get(f"{BASE_URL}/insights/{clip_id}")
insights = response.json()['insights']
for insight in insights:
    print(f"\n{insight['title']} ({insight['category']})")
    print(f"  {insight['description']}")
    for tip in insight['tips']:
        print(f"  - {tip}")
```

### JavaScript/Fetch

```javascript
const BASE_URL = 'http://localhost:8000/api/v1';

// Upload video
const formData = new FormData();
formData.append('file', videoFile);
formData.append('game_title', 'valorant');

const uploadResponse = await fetch(`${BASE_URL}/upload`, {
  method: 'POST',
  body: formData
});

const { clip_id } = await uploadResponse.json();

// Get insights
const insightsResponse = await fetch(`${BASE_URL}/insights/${clip_id}`);
const { insights } = await insightsResponse.json();

insights.forEach(insight => {
  console.log(`${insight.title} (${insight.category})`);
  console.log(`  ${insight.description}`);
  insight.tips.forEach(tip => console.log(`  - ${tip}`));
});
```

## WebSocket (Coming Soon)

Real-time analysis updates via WebSocket connection.

```
ws://localhost:8000/api/v1/ws/analysis/{clip_id}
```
