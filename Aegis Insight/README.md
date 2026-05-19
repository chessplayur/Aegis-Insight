# Aegis Insight

A rule-based gaming performance analysis platform that transforms gameplay video into actionable coaching insights without AI.

## Overview

Aegis Insight bridges the gap between gameplay execution and tactical mastery by leveraging:
- **Computer Vision**: YOLO object detection, OCR for UI extraction
- **Temporal Modeling**: Transformer-based sequence analysis for player positioning
- **Rule-Based Analysis**: Deterministic coaching insights based on performance thresholds
- **Statistical Analysis**: Benchmark comparisons and trend tracking

## Key Features

✅ **Auto-Game Detection** - Identifies game title within 5 seconds  
✅ **Real-time Analysis** - 2x clip duration latency (60s clip = 120s analysis)  
✅ **Spatial Mapping** - 2D heatmap generation from map landmarks  
✅ **Mechanical Scoring** - TTK and input accuracy metrics  
✅ **Rule-Based Coaching** - Deterministic insights based on performance thresholds  
✅ **Benchmark Comparison** - Compare performance against predefined standards  
✅ **Trend Analysis** - Track performance improvements over time  
✅ **Export Functionality** - Export analysis as JSON or text summaries  

## Project Structure

```
Aegis Insight/
├── backend/              # FastAPI application
│   ├── app/
│   │   ├── core/        # Config, security, dependencies
│   │   ├── models/      # Database models, schemas
│   │   ├── routes/      # API endpoints
│   │   ├── services/    # Business logic
│   │   └── utils/       # Helpers, validators
│   ├── requirements.txt
│   └── main.py
├── frontend/            # React dashboard
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── ...
├── ml_models/          # ML pipeline
│   ├── cv_pipeline/    # YOLO, OCR, detection
│   └── temporal_modeling/  # Transformer models
├── docs/               # Documentation
└── docker-compose.yml  # Container orchestration
```

## Quick Start

### Windows Users (Recommended)
Simply double-click the startup script:
- **Option 1**: `START.bat` (Command Prompt)
- **Option 2**: `START.ps1` (PowerShell)

This will:
- ✅ Check prerequisites
- ✅ Set up virtual environments
- ✅ Install all dependencies
- ✅ Start backend and frontend automatically

For detailed Windows setup guide, see [WINDOWS_SETUP.md](WINDOWS_SETUP.md)

### macOS/Linux

#### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

#### Frontend
```bash
cd frontend
npm install
npm start
```

## Configuration

Create `.env` in root:
```
DATABASE_URL=sqlite:///./test.db
FFmpeg_PATH=/path/to/ffmpeg
```

## API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/upload` | POST | Upload video clip |
| `/process/{job_id}` | GET | Check processing status |
| `/analysis/{clip_id}` | GET | Retrieve analysis results |
| `/insights/{clip_id}` | GET | Get rule-based coaching insights |
| `/insights/{clip_id}/summary` | GET | Get performance summary |
| `/statistics/{clip_id}/benchmarks` | GET | Compare against benchmarks |
| `/statistics/trends` | POST | Analyze performance trends |
| `/export/{clip_id}/json` | GET | Export analysis as JSON |
| `/export/{clip_id}/summary` | GET | Export analysis as text |
| `/heatmap/{clip_id}` | GET | Generate spatial heatmap |

## Development

### Install Dev Dependencies
```bash
pip install -r requirements-dev.txt
```

### Run Tests
```bash
pytest backend/tests
```

### Format Code
```bash
black backend/
pylint backend/
```

## ML Pipeline Flow

1. **Ingestion** → FFmpeg normalizes to 1080p @ 60fps
2. **Event Detection** → Lightweight detector at 5fps finds combat
3. **Deep Analysis** → YOLO at 60fps on high-action segments
4. **State Extraction** → OCR + heuristic mapping → Game State Log
5. **Temporal Modeling** → Transformer tracks positioning over time
6. **Rule-Based Insights** → Deterministic analysis generates coaching insights
7. **Statistical Analysis** → Benchmark comparisons and trend tracking

## Roadmap - Phase 1 (Beta)

- [ ] Valorant-exclusive MVP
- [ ] 5,000+ hours Radiant gameplay dataset
- [ ] TensorRT optimization for NVIDIA GPU
- [ ] React dashboard with synchronized video player
- [ ] Timeline of Errors visualization

## Performance Targets

- **Auto-Detection**: < 5 seconds
- **Total Processing**: ≤ 2x clip duration
- **Rule-Based Insights**: < 100ms latency
- **Statistical Analysis**: < 50ms latency

## Technology Stack

| Component | Technology |
|-----------|------------|
| Object Detection | YOLOv8 |
| Sequence Modeling | Transformer (PyTorch) |
| Rule-Based Analysis | Custom threshold-based logic |
| Statistical Analysis | NumPy, SciPy |
| Backend Framework | FastAPI |
| Frontend Framework | React + TypeScript |
| Video Processing | FFmpeg |
| Database | PostgreSQL / SQLite |

## Contributing

1. Create feature branch: `git checkout -b feature/your-feature`
2. Commit changes: `git commit -am "Add feature"`
3. Push to branch: `git push origin feature/your-feature`
4. Create pull request

## License

Proprietary - Aegis Insight

## Support

For issues, feature requests, or questions:
- GitHub Issues: [Create an issue]
- Email: support@aegisinsight.dev
