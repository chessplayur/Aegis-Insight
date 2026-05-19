# Architecture Overview

## System Design

Aegis Insight follows a **microservices-inspired architecture** with these main components:

```
┌─────────────────────────────────────────────────────────────┐
│                     React Dashboard                         │
│              (Video Upload, Results Visualization)          │
└────────────────────────────┬────────────────────────────────┘
                             │ HTTP/REST
┌────────────────────────────▼────────────────────────────────┐
│                    FastAPI Backend                          │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ Routes Layer (Upload, Analysis, Insights)           │  │
│  ├──────────────────────────────────────────────────────┤  │
│  │ Services Layer                                       │  │
│  │  - Video Processor (async task queue)               │  │
│  │  - Rule-Based Insights Service (coaching insights)  │  │
│  │  - Analysis Orchestrator                            │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
        │                    │
        ▼                    ▼
   ┌─────────┐          ┌─────────────┐
   │ ML      │          │ PostgreSQL  │
   │ Pipeline│          │ Database    │
   │ (Local) │          │             │
   └─────────┘          └─────────────┘
        │
   ┌────┴────────────────────┐
   │                         │
   ▼                         ▼
┌─────────────────┐   ┌──────────────────┐
│ CV Pipeline     │   │ Temporal Modeling│
│ - YOLO          │   │ - Transformers   │
│ - OCR           │   │ - Positioning    │
│ - Crosshair Det │   │ - Movement Track │
└─────────────────┘   └──────────────────┘
```

## Component Breakdown

### Frontend (React)
- **Dashboard**: View uploaded clips and analysis results
- **Upload Page**: Drag-and-drop video upload interface
- **Analysis Page**: Detailed results with charts and insights
- **State Management**: Zustand for clip and analysis data

### Backend (FastAPI)
- **Routes**: REST endpoints for upload, analysis, insights
- **Services**: Business logic and third-party integrations
- **Core**: Configuration, security, database models
- **Utils**: Helper functions for validation and processing

### ML Pipeline
- **CV Pipeline** (Computer Vision):
  - YOLOv8 for object detection
  - OCR for UI element extraction
  - Crosshair detection and tracking
  
- **Temporal Modeling**:
  - Transformer-based sequence analysis
  - Player positioning tracking
  - Movement pattern analysis

### External Services
- **PostgreSQL**: Persistent data storage (production)
- **Redis**: Caching and task queue (optional)

## Data Flow

### Video Analysis Pipeline

```
1. USER UPLOAD
   └─→ Video file uploaded via REST API
       └─→ Metadata stored in database
       └─→ Processing job queued

2. VIDEO NORMALIZATION (FFmpeg)
   └─→ Convert to 1080p @ 60fps
       └─→ Extract frames for analysis

3. EVENT DETECTION (Lightweight)
   └─→ Run detector at 5fps
       └─→ Identify combat/action moments
       └─→ Flag segments for deep analysis

4. DEEP ANALYSIS (High-Performance)
   └─→ YOLO detection at 60fps
       └─→ Extract player positions
       └─→ Detect enemies, projectiles, UI elements
       └─→ OCR for health, ammo, economy
       └─→ Crosshair position tracking

5. TEMPORAL MODELING
   └─→ Track movement over time
       └─→ Identify positioning clusters
       └─→ Analyze movement patterns
       └─→ Generate heatmap data

6. GAME STATE RECONSTRUCTION
   └─→ Merge frame-level detections
       └─→ Build timeline of key events
       └─→ Calculate mechanical metrics

7. RULE-BASED COACHING
   └─→ Apply deterministic rules to game state analysis
       └─→ Generate structured insights
       └─→ Categorize by mechanics/positioning/game-sense
       └─→ Create actionable recommendations

8. RESULTS STORAGE & DELIVERY
   └─→ Store analysis in database
       └─→ Return to frontend for visualization
```

## Key Design Decisions

### 1. Variable-Rate Sampling
- Run lightweight event detector at 5fps
- Trigger expensive 60fps analysis only for combat segments
- Reduces computational load by ~90%

### 2. Template Matching for UI
- Use relative coordinates instead of absolute pixels
- More robust to game updates that move UI elements
- Maintains accuracy across patch versions

### 3. Rule-Based Analysis
- Deterministic insights based on performance thresholds
- No external API dependencies
- Fast and consistent results

### 4. Async Processing
- Video processing runs in background
- Users can upload multiple clips
- WebSocket support for real-time progress (planned)

### 5. Modular Game Support
- Pluggable game adapters for Valorant, Apex, CS2
- Different detection models per game
- Shared temporal modeling infrastructure

## Performance Targets

| Component | Target | Strategy |
|-----------|--------|----------|
| Auto-Detection | < 5s | Quick hash-based game detection |
| Total Processing | ≤ 2x clip duration | Variable rate sampling |
| Event Detection | < 100ms/frame | Lightweight model |
| Deep Analysis | < 33ms/frame | GPU optimization, batching |
| Groq Inference | < 2s | Fast LLM model, caching |
| Vector Search | < 100ms | Pinecone indexing |

## Scaling Considerations

### Horizontal Scaling
- Stateless backend allows multiple instances
- Load balance with Nginx/HAProxy
- Shared database (PostgreSQL)
- Message queue (Redis) for task distribution

### Vertical Scaling
- Multi-GPU support for model inference
- Model quantization (INT8) for efficiency
- Model server (ONNX Runtime, TensorRT)

### Caching Strategy
- Cache Groq responses by game state hash
- Cache YOLO detections for similar frames
- Redis for session/job state

## Security

- Environment variables for API keys
- No sensitive data in logs
- Input validation on all endpoints
- CORS configuration for frontend
- Rate limiting (planned)
- Authentication/authorization (planned)

## Testing Strategy

- Unit tests for services
- Integration tests for API endpoints
- Mock tests for external services
- Performance benchmarks for ML pipeline

## Monitoring & Logging

- Structured logging (JSON format)
- Error tracking and alerting (planned)
- Performance metrics collection
- Database query logging (dev mode)

## Future Enhancements

1. **Real-time WebSocket Support**: Stream analysis results as processing completes
2. **Model Fine-tuning**: Retrain detection models on game-specific datasets
3. **Multi-clip Analysis**: Batch processing for longer gameplay sessions
4. **Team Analytics**: Aggregate coaching across team members
5. **Custom Game Support**: Framework for adding new games
6. **Mobile App**: Native apps for on-the-go replay review
